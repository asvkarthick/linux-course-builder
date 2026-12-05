// SPDX-License-Identifier: GPL-2.0
/*
 * course_probe.ko - template for "observe a subsystem from inside" teaching modules.
 *
 *  - counting kprobes on internal functions, each with an optional fallback symbol
 *    (internal names change between kernel versions: grep the pinned tree to fill them in)
 *  - one kretprobe measuring latency into a log2 histogram (microseconds)
 *  - results in /proc/course_probe (seq_file, proc_create_single)
 *  - missing symbols are skipped with a warning instead of failing the load
 *
 * Build: make     Load: sudo insmod course_probe.ko     Read: cat /proc/course_probe
 */
#include <linux/atomic.h>
#include <linux/kprobes.h>
#include <linux/ktime.h>
#include <linux/math64.h>
#include <linux/module.h>
#include <linux/proc_fs.h>
#include <linux/seq_file.h>
#include <linux/spinlock.h>

#define NBUCKETS 32

struct counter_probe {
	const char *symbols[2];   /* preferred name, fallback for other kernel versions */
	const char *label;
	struct kprobe kp;
	atomic64_t hits;
	bool registered;
};

/* EDIT: functions to count */
static struct counter_probe probes[] = {
	{ { "vfs_read", NULL }, "vfs_read calls" },
	{ { "vfs_write", NULL }, "vfs_write calls" },
};

/* EDIT: function whose latency to measure */
static const char *timed_symbol = "vfs_fsync_range";

static atomic64_t timed_calls, timed_ns_total;
static u64 timed_ns_max, hist[NBUCKETS];
static DEFINE_SPINLOCK(hist_lock);
static bool kret_registered;

struct timing { ktime_t start; };

static int t_entry(struct kretprobe_instance *ri, struct pt_regs *regs)
{
	((struct timing *)ri->data)->start = ktime_get();
	return 0;
}

static int t_return(struct kretprobe_instance *ri, struct pt_regs *regs)
{
	u64 ns = ktime_to_ns(ktime_sub(ktime_get(), ((struct timing *)ri->data)->start));
	u64 us = ns / 1000;
	unsigned long flags;
	int b = 0;

	while (us > 1 && b < NBUCKETS - 1) {
		us >>= 1;
		b++;
	}
	atomic64_inc(&timed_calls);
	atomic64_add(ns, &timed_ns_total);
	spin_lock_irqsave(&hist_lock, flags);
	hist[b]++;
	if (ns > timed_ns_max)
		timed_ns_max = ns;
	spin_unlock_irqrestore(&hist_lock, flags);
	return 0;
}

static struct kretprobe krp = {
	.entry_handler = t_entry,
	.handler = t_return,
	.data_size = sizeof(struct timing),
	.maxactive = 16,
};

static int count_pre(struct kprobe *p, struct pt_regs *regs)
{
	atomic64_inc(&container_of(p, struct counter_probe, kp)->hits);
	return 0;
}

static int show(struct seq_file *m, void *v)
{
	u64 n = atomic64_read(&timed_calls), local[NBUCKETS], max;
	unsigned long flags;
	int i;

	for (i = 0; i < ARRAY_SIZE(probes); i++)
		seq_printf(m, "%-24s %-28s %12lld%s\n", probes[i].label,
			   probes[i].registered ? probes[i].kp.symbol_name : probes[i].symbols[0],
			   atomic64_read(&probes[i].hits), probes[i].registered ? "" : "  (not probed)");
	spin_lock_irqsave(&hist_lock, flags);
	memcpy(local, hist, sizeof(local));
	max = timed_ns_max;
	spin_unlock_irqrestore(&hist_lock, flags);
	seq_printf(m, "\n%s: %lld calls%s\n", timed_symbol, n, kret_registered ? "" : " (not probed)");
	if (n) {
		seq_printf(m, "  avg %llu us, max %llu us\n",
			   div64_u64(atomic64_read(&timed_ns_total), n) / 1000, max / 1000);
		for (i = 0; i < NBUCKETS; i++)
			if (local[i])
				seq_printf(m, "  [%8llu, %8llu) us %8llu\n", i ? 1ULL << i : 0ULL,
					   1ULL << (i + 1), local[i]);
	}
	return 0;
}

static struct proc_dir_entry *entry;

static int register_counter(struct counter_probe *cp)
{
	int i, ret = -ENOENT;

	for (i = 0; i < 2 && cp->symbols[i]; i++) {
		memset(&cp->kp, 0, sizeof(cp->kp));
		cp->kp.symbol_name = cp->symbols[i];
		cp->kp.pre_handler = count_pre;
		ret = register_kprobe(&cp->kp);
		if (!ret) {
			cp->registered = true;
			return 0;
		}
	}
	pr_warn("course_probe: cannot probe %s (%d)\n", cp->symbols[0], ret);
	return ret;
}

static void unregister_all(void)
{
	int i;

	for (i = 0; i < ARRAY_SIZE(probes); i++)
		if (probes[i].registered)
			unregister_kprobe(&probes[i].kp);
	if (kret_registered)
		unregister_kretprobe(&krp);
}

static int __init cp_init(void)
{
	int i, ok = 0;

	for (i = 0; i < ARRAY_SIZE(probes); i++)
		ok += register_counter(&probes[i]) == 0;
	krp.kp.symbol_name = timed_symbol;
	kret_registered = register_kretprobe(&krp) == 0;
	if (!ok && !kret_registered)
		return -ENOENT;
	entry = proc_create_single("course_probe", 0444, NULL, show);
	if (!entry) {
		unregister_all();
		return -ENOMEM;
	}
	return 0;
}

static void __exit cp_exit(void)
{
	proc_remove(entry);
	unregister_all();
}

module_init(cp_init);
module_exit(cp_exit);
MODULE_LICENSE("GPL");
MODULE_DESCRIPTION("Teaching template: kprobe counters + kretprobe latency histogram");
