/* Embed the PS2SDK audsrv IOP module for standalone ELF loading.
 * The binary is from the local SDK and is not copied into our sources. */
    .section .rodata
    .balign 16
    .globl gd_ps2_audsrv_irx_begin
gd_ps2_audsrv_irx_begin:
#ifndef GDPS2_AUDSRV_IRX
#define GDPS2_AUDSRV_IRX "psdevwindows/ps2sdk/iop/irx/audsrv.irx"
#endif
    .incbin GDPS2_AUDSRV_IRX
    .globl gd_ps2_audsrv_irx_end
gd_ps2_audsrv_irx_end:
    .balign 16
