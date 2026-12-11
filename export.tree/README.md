# HCP Pipelines' fs_LR surface template

The standard meshes of fs_LR, the cortical surface atlas of the Human Connectome Project (HCP):
"HCP data are generally on a standard fs_LR mesh (left and right hemispheres aligned)" (Coalson et
al., 2017). Van Essen et al. (2012) described fs_LR, "a hybrid version of the FreeSurfer "fsaverage"
atlas whose left and right hemispheres are in precise geographic correspondence". The template holds
the fs_LR spheres at 32k, 59k and 164k vertices per hemisphere, their medial-wall masks, and two kinds
of files to resample data between fs_LR and fsaverage: the fs_LR spheres registered to fsaverage and
group-average vertex areas. The HCP Pipelines distribute them in their GitHub repository
https://github.com/Washington-University/HCPpipelines (folder `global/templates/standard_mesh_atlases`),
whose `00_README.txt`, signed by Tim Coalson, Matt Glasser, Mike Harms and David Van Essen, describes
them (Coalson et al., 2016). The template also holds the 32k average surfaces of the Conte69 atlas
(Van Essen et al., 2012), from another source (below). The sister template in TemplateFlow is
fsaverage, to which the fsaverage files this template held moved in March 2020.

## Participants

The fs_LR spheres are generated meshes. No source says from which participants, if any, the
medial-wall masks were drawn. Three kinds of files are group averages:

- The Conte69 surfaces average 69 individual subjects, 38 males and 31 females aged 9 to 45,
  "scanned under the auspices of the Conte Center for the Neuroscience of Mental Disorders" (Van
  Essen et al., 2012). The atlas page speaks of "69 healthy adults (“Conte69”)" (Van Essen Lab,
  2012), but the paper's age range includes children. The paper gives no scanner or sequences; it
  refers to Glasser & Van Essen (2011), who used the same data set for myelin maps.
- The vertex areas average HCP900 subjects (Coalson et al., 2017; below); the number is not given.
- The `space-fsaverage` spheres come from a group registration computed on HCP subjects (Coalson et
  al., 2017; below); the number is not given.

## Methods

The fs_LR spheres have radius 100 mm and "have correspondence between the vertices of the L and R
hemispheres" (Coalson et al., 2016): at each density, the left sphere is the right sphere mirrored in
x. The 164k spheres, an "Equal-area mesh, generated using Tim Coalson's PolyhedronNew algorithm"
(their metadata; made with Caret5), also have upstream names that begin with "fsaverage" "for
historical reasons"; they are not FreeSurfer's fsaverage spheres. The 32k spheres have the
coordinates and triangles of the spheres of the Conte69 release, and were named
`Conte69.{L,R}.sphere.32k_fs_LR.surf.gii` in HCPpipelines until 2013. The 59k spheres were made with
Connectome Workbench 1.0 (`wb_command -surface-create-sphere 60000`, then `-surface-flip-lr` for the
left) and added to HCPpipelines in 2016. The 32k and 59k meshes are those of the HCP's 91k and 170k
grayordinate spaces: their masks keep 59,412 and 108,441 vertices (left and right together) of the
91,282 and 170,494 grayordinates.

The medial-wall masks are HCPpipelines' `atlasroi` files, which "define the cortical area that is
considered outside the medial wall for the standard grayordinate spaces" (Coalson et al., 2016). The
164k masks entered HCPpipelines in 2012 as `CCNMD_MyelinMapping.{L,R}.Atlas_Cortex_ROI.164k_fs_LR`;
the metadata of the 32k masks say they were "Deformed from" it with a Caret5 deformation map, and
those of the 59k masks that they were resampled from it (`wb_command -metric-resample ... -largest`).
The metadata of the 164k masks name an fsaverage medial-wall file
(`fsaverage.L+R.MedialWall.164k_fs_LR.metric`) and probabilistic architectonic maps deformed from
fsaverage to fs_LR. The medial wall holds 8.5 to 9.0% of the vertices.

The vertex areas were made "by computing the per-vertex surface area of each HCP900 subject’s
native-space midthickness surface, after resampling it to the specified mesh. These files were then
averaged across subjects." Since "a group-average surface loses a large amount of surface area",
they "are used in place of an anatomical surface" to weight the resampling of group-average data
(option `-area-metrics` of `wb_command`; Coalson et al., 2017). At 32k they sum to 94,040 mm²
(left) and 94,594 mm² (right), 1.36 times the area of the Conte69 average midthickness.

The `space-fsaverage` spheres "are the fs_LR spheres registered to fsaverage, meaning that they
“line up” with the fsaverage standard spheres" (Coalson et al., 2017): they keep the triangles of the
fs_LR spheres, with the vertices moved over the sphere. The first versions (2016) used "a Caret5
landmark-based registration (Van Essen et al., 2012)"; HCPpipelines' commit eee524bc (authored
2017-04-19, committed 2017-05-09) replaced them with "an exact group registration difference between
fsaverage and fs_LR, using the same concept as “dedrifting” (Abdollahi et al., 2014)", an update the
FAQ dates to May 2017. This template holds the 2017 files. They are HCP files on the fs_LR mesh, not
FreeSurfer files; the fsaverage spheres they pair with are in HCPpipelines' `resample_fsaverage/`, not
here.

The Conte69 atlas was "derived from Freesurfer segmentation, surface reconstruction, and registration
to the fsaverage left and right hemispheres, followed by interhemispheric registration to the
left-right hybrid atlas" (Van Essen Lab, 2012); Van Essen et al. (2012) describe "FreeSurfer
segmentation and Energy-SBR registration" of the 69 subjects. Each subject was registered affinely
with FLIRT to `MNI152_T1_1mm` of FSL 4.1.7, and that transform was applied to the FreeSurfer white,
pial and midthickness surfaces before they were resampled to fs_LR; the midthickness surfaces were
then averaged separately for each hemisphere (Van Essen et al., 2012). Each average midthickness "is
the average of" 69 individual 32k midthickness surfaces (its metadata); the inflated and very
inflated surfaces list the same files, followed by two and three Caret5 inflation steps. The atlas
page says the release "benefits from several refinements in surface generation ... compared to the
published data" (Van Essen Lab, 2012), without describing them.

## Files

The 24 files other than the Conte69 surfaces were, byte for byte, those of HCPpipelines'
`standard_mesh_atlases` (checked at commit ec72955, November 2026), where none has changed since
commit eee524bc (committed 2017-05-09). TemplateFlow added them in 2019.

The six Conte69 surfaces are those of the Van Essen Lab's Workbench release of the atlas at 32k
(`Conte69_atlas-v2.LR.32k_fs_LR.wb.zip`, version 2, 2012; Van Essen et al., 2012). The lab
distributed it through its SumsDB database, which "suffered a catastrophic failure in 2016" (Van
Essen Lab, 2012). TemplateFlow added the surfaces in November 2021 without recording where they came
from; the copy compared byte for byte, in the Midnight Scan Club's GitHub repository
https://github.com/MidnightScanClub/MSCcodebase (`Utilities/Conte69_atlas-v2.LR.32k_fs_LR.wb`), has
six surfaces identical to TemplateFlow's. That repository has no license. TemplateFlow does
not hold the lab's 164k release. `template_description.json` lists as authors the four signers of
`00_README.txt`; cite Van Essen et al. (2012) for the Conte69 surfaces.

In December 2026, the six medial-wall masks became GIFTI label files (`scripts/mask_to_label.py`;
see `CHANGES`). They held the `atlasroi` files as they are: metric files under a `.label.gii` name,
with float32 values 1.0 (cortex) and -0.0 (medial wall), intent NIFTI_INTENT_NONE (NORMAL at 59k)
and a label table with the single entry 0 "???". They now hold int32 values under
NIFTI_INTENT_LABEL, as the GIFTI format sets for label files, labelled 0 "medial wall" and 1
"cortex"; their vertices and metadata are HCPpipelines'. Code that reads them as true or false, as
sMRIPrep and niworkflows do, selects the same vertices. TemplateFlow 2.0 renames them from
`desc-nomedialwall_dparc` to `desc-nomedialwall_mask`, and puts `hemi` first in the names of the
Conte69 surfaces (templateflow/templateflow#178) and, in the same migration, of the `space-fsaverage`
spheres; released clients still find the files under their old names. The `desc-vaavg_midthickness`
files keep their names, although they hold vertex areas, not surfaces.

| Files | Content | Upstream file |
|---|---|---|
| `hemi-{L,R}_den-{32k,59k,164k}_sphere.surf.gii` | fs_LR spheres: 32,492, 59,292 and 163,842 vertices | `{L,R}.sphere.{32,59,164}k_fs_LR.surf.gii` |
| `hemi-{L,R}_den-{32k,59k,164k}_desc-nomedialwall_mask.label.gii` | Medial-wall masks: 1 cortex, 0 medial wall | `{L,R}.atlasroi.{32,59,164}k_fs_LR.shape.gii` |
| `hemi-{L,R}_space-fsaverage_den-{32k,59k,164k}_sphere.surf.gii` | fs_LR spheres registered to fsaverage (2017) | `resample_fsaverage/fs_LR-deformed_to-fsaverage.{L,R}.sphere.{32,59,164}k_fs_LR.surf.gii` |
| `hemi-{L,R}_den-{32k,59k,164k}_desc-vaavg_midthickness.shape.gii` | Group-average vertex areas (mm²) | `resample_fsaverage/fs_LR.{L,R}.midthickness_va_avg.{32,59,164}k_fs_LR.shape.gii` |
| `hemi-{L,R}_den-32k_{midthickness,inflated,veryinflated}.surf.gii` | Conte69 average surfaces | `Conte69.{L,R}.{midthickness,inflated,very_inflated}.32k_fs_LR.surf.gii` |

HCPpipelines' folder also holds files TemplateFlow does not: 79k spheres and medial-wall masks (added
in October 2026), FreeSurfer's fsaverage spheres and the vertex areas on their meshes, the MSMSulc
template (`refsulc`), flat maps of the Colin subject and the subcortical volumes of the grayordinate
spaces.

## License

The HCP Pipelines license (`LicenseRef-HCPpipelines`, in `LICENSE`): "Redistribution and use in
source and binary forms, with or without modification, is permitted provided that the following
conditions are met". TemplateFlow applies it to the Conte69 surfaces too, although they are not part
of HCPpipelines and no license for them was found: the atlas page states none for the data (its
footer, "Content is available under GNU Free Documentation License 1.2.", reads as the wiki's
notice), and MSCcodebase has none. Before 2.0, `template_description.json` said "See LICENSE file",
and there was no `LICENSE`.

## References

- Abdollahi RO, Kolster H, Glasser MF, Robinson EC, Coalson TS, Dierker D, Jenkinson M, Van Essen DC,
  Orban GA (2014). Correspondences between retinotopic areas and myelin maps in human visual cortex.
  NeuroImage 99:509-524. https://doi.org/10.1016/j.neuroimage.2014.06.042
- Coalson T, Glasser M, Harms M, Van Essen D (2016). `standard_mesh_atlases/00_README.txt`, HCP
  Pipelines. https://github.com/Washington-University/HCPpipelines/blob/ec7295569797d08deae36df1821bb07e40c65cea/global/templates/standard_mesh_atlases/00_README.txt
- Coalson T, Van Essen D, Glasser M (2017). hcp-users FAQ #9: How do I map data between FreeSurfer
  and HCP? Updated 8 May, 2017.
  http://web.archive.org/web/20220121031606id_/https://wiki.humanconnectome.org/download/attachments/63078513/Resampling-FreeSurfer-HCP_5_8.pdf
- Glasser MF, Van Essen DC (2011). Mapping human cortical areas in vivo based on myelin content as
  revealed by T1- and T2-weighted MRI. J Neurosci 31(32):11597-11616.
  https://doi.org/10.1523/JNEUROSCI.2180-11.2011
- Van Essen DC, Glasser MF, Dierker DL, Harwell J, Coalson T (2012). Parcellations and hemispheric
  asymmetries of human cerebral cortex analyzed on surface-based atlases. Cereb Cortex
  22(10):2241-2262. https://doi.org/10.1093/cercor/bhr291
- Van Essen Lab (2012). Conte69 Human Surface-based Atlas and Reference Data.
  http://web.archive.org/web/20220126213433/http://brainvis.wustl.edu/wiki/index.php/Caret:Atlases/Conte69_Atlas
