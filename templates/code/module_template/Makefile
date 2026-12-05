# Out-of-tree module. Guest: sudo apt install linux-headers-$(uname -r)
# Against your own tree: make KDIR=~/topic-lab/linux
obj-m := course_probe.o
KDIR ?= /lib/modules/$(shell uname -r)/build

all:
	$(MAKE) -C $(KDIR) M=$(CURDIR) modules

clean:
	$(MAKE) -C $(KDIR) M=$(CURDIR) clean
