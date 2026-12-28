ENTRY(reset)
MEMORY {
    FLASH (rx) : ORIGIN = 0x08000000, LENGTH = 8K
    RAM (rwx) : ORIGIN = 0x20000000, LENGTH = 184K
}
SECTIONS {
 .text : { KEEP(*(.vectors)) *(.text*) *(.rodata*) . = ALIGN(4); } > FLASH
 .data : { _sd = .; *(.data*) . = ALIGN(4); _ed = .; } >RAM AT>FLASH
 _ld = LOADADDR(.data);
 .bss (NOLOAD) : { . = ALIGN(32); _sb = .; *(.bss*) *(COMMON) . = ALIGN(4); _eb = .; } >RAM
 /DISCARD/ : { *(.ARM.exidx*) *(.ARM.extab*) *(.comment*) *(.eh_frame*) }
}
