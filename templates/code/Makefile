# Build all user-space programs:  make        Kernel modules:  make modules
# Add every program (without .c) to PROGS; list those that need a library in LIB_PROGS.
CC      ?= gcc
CFLAGS  ?= -O2 -g -Wall -Wextra -Wno-unused-parameter
PROGS     := week1/hello
LIB_PROGS :=
# Optional library via pkg-config, overridable for a source build: make LIB_PREFIX=$HOME/x
LIB     ?= liburing
ifdef LIB_PREFIX
LIB_CFLAGS := -I$(LIB_PREFIX)/include
LIB_LIBS   := -L$(LIB_PREFIX)/lib -Wl,-rpath,$(LIB_PREFIX)/lib -l$(patsubst lib%,%,$(LIB))
else
LIB_CFLAGS := $(shell pkg-config --cflags $(LIB) 2>/dev/null)
LIB_LIBS   := $(shell pkg-config --libs $(LIB) 2>/dev/null)
endif
MODULE_DIRS := $(wildcard week*/modules/*)

all: $(PROGS) $(LIB_PROGS)

$(PROGS): %: %.c
	$(CC) $(CFLAGS) -o $@ $<

$(LIB_PROGS): %: %.c
	$(CC) $(CFLAGS) $(LIB_CFLAGS) -o $@ $< $(LIB_LIBS)

modules:
	@for d in $(MODULE_DIRS); do $(MAKE) -C $$d || exit 1; done

clean:
	rm -f $(PROGS) $(LIB_PROGS)
	-@for d in $(MODULE_DIRS); do $(MAKE) -C $$d clean >/dev/null 2>&1; done

.PHONY: all clean modules
