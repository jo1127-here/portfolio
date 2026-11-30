# Positron Emission Tomography and Computed Tomography Alignment

A Python workflow for visualizing aligned CT, PET SUV, and lesion segmentation. The script uses SimpleITK to resample CT with linear interpolation and lesion labels with nearest-neighbor interpolation, using PET as the reference grid. It checks the output geometry and displays the axial slice with the largest segmented lesion area.

The inputs share a physical coordinate frame. The workflow uses an identity transform to resample existing volumes onto a common voxel grid. It does not estimate a registration transform or generate lesion masks.

## Run locally

Install the dependencies and pass a local imaging directory to the script.

```sh
pip install numpy pandas SimpleITK matplotlib ipython
python align_positron_emission_tomography_and_computed_tomography.py /path/to/imaging-root
```

The input directory should have `CT`, `PET`, and `SEG` subdirectories, each containing the same case folder name. The expected filenames are `body_ct.nii.gz`, `body_suv.nii.gz`, and `body_seg.nii.gz`, respectively. The script selects the first case available across all three modalities.

## Example output

[Open the axial four-panel figure](outputs/positron-emission-and-computed-tomography-voxel-grid-alignment.png). It shows resampled CT, PET SUV, CT with the existing ground-truth lesion mask, and CT/PET fusion with the same mask. The cyan contours mark the existing labels on a shared PET-grid slice.

## Research question and contribution

I built a preprocessing workflow to put CT and an existing lesion mask on the PET grid so an axial slice can be inspected across modalities. The pipeline uses SimpleITK linear interpolation for CT intensities and nearest-neighbor interpolation for mask labels, then checks size, spacing, origin, and direction.

## Limitations

The inputs are assumed to share physical coordinates. Matching grid metadata confirms that resampling produced a common grid. Anatomical registration accuracy requires a separate assessment. The figure is a single-slice example of spatial preprocessing.

## Data availability and responsible sharing

The inputs are paired 3D CT, PET SUV, and existing lesion-mask volumes in NIfTI format. The notebook does not establish the exact dataset release used for the displayed example. This project publishes the alignment script and a rendered four-panel example with case labels and file metadata removed. Source volumes and patient identifiers are excluded. A local rerun requires access to the underlying image triplets.
