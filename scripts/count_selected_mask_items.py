#!/usr/bin/python
# ================================
# (C)2026 Dmytro Holub
# heap3d@gmail.com
# --------------------------------
# EMAG
# modo python
# count selected mask items

from typing import Iterable

import modo
import modo.constants as c

from h3d_utilites.scripts.h3d_utils import safe_type, itype_str


def main():
    selected = modo.Scene().selected
    selected_masks = get_masks_from(selected)
    masks_count = len(selected_masks)
    print(f'Count of selected mask items: {masks_count}')
    modo.dialogs.alert(title='Selected Mask Items Count', message=f'Count of selected mask items: {masks_count}')


def get_masks_from(items: Iterable[modo.Item]) -> list[modo.Item]:
    masks = [item for item in items if safe_type(item) == itype_str(c.MASK_TYPE)]
    return masks


if __name__ == '__main__':
    main()
