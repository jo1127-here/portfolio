# PET/CT Spatial Alignment

A Python workflow for visualizing aligned CT, PET SUV, and lesion segmentation. The script uses SimpleITK to resample CT with linear interpolation and lesion labels with nearest-neighbor interpolation, using PET as the reference grid. It checks the output geometry and displays the axial slice with the largest segmented lesion area.

The inputs share a physical coordinate frame. The workflow uses an identity transform to resample existing volumes onto a common voxel grid. It does not estimate a registration transform or generate lesion masks.

## Run locally

Install the dependencies and pass a local imaging directory to the script.

```sh
pip install numpy pandas SimpleITK matplotlib ipython
python pet_ct_alignment.py /path/to/imaging-root
```

The input directory should have `CT`, `PET`, and `SEG` subdirectories, each containing the same case folder name. The expected filenames are `body_ct.nii.gz`, `body_suv.nii.gz`, and `body_seg.nii.gz`, respectively. The script selects the first case available across all three modalities.

## Example output

[Open the axial four-panel figure](outputs/pet-ct-voxel-grid-alignment.png). It shows resampled CT, PET SUV, CT with the existing ground-truth lesion mask, and CT/PET fusion with the same mask. The cyan contours mark the existing labels on a shared PET-grid slice.
