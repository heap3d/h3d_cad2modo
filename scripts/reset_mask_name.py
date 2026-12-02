#!/usr/bin/python
# ================================
# (C)2026 Dmytro Holub
# heap3d@gmail.com
# --------------------------------
# EMAG
# modo python
# reset mask name for selected mask items

import modo

from h3d_cad2modo.scripts.count_selected_mask_items import get_masks_from


def main():
    selected = modo.Scene().selected
    selected_masks = get_masks_from(selected)
    for mask in selected_masks:
        mask.name = ''


if __name__ == '__main__':
    main()
