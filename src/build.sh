set -e
rm -f index_prepad.html; python3 patch_3d.py; python3 patch_pad.py; python3 patch_feel.py; python3 patch_sym.py; python3 patch_shot.py; python3 patch_dunk.py; python3 patch_oop.py; python3 patch_pnr.py; python3 patch_def.py; python3 patch_hp.py; python3 patch_flow.py; python3 patch_off.py; python3 patch_press.py; python3 patch_inb.py; node --check game.js; echo SYNTAX
