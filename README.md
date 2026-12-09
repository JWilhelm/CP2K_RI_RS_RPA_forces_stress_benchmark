# CP2K RI-RS RPA with k-points: forces and stress tensor, benchmark against finite differences

Benchmark for the CP2K pull request "RI-RS RPA with k-points: forces and stress tensor".
Analytic forces and stress tensor of the RPA total energy E = E^DFT − E^xc + E^EXX + E_c^RPA
(`&RI_RS_RPA`, k-points) are compared with central finite differences of the energy
(`RUN_TYPE DEBUG`). Every case is run twice: forces with DX 0.002 and 0.001 bohr, stress with
cell strains DX 0.01 and 0.005. The finite difference is Richardson-extrapolated,
FD_R = (4 FD(DX/2) − FD(DX)) / 3.

The test set is all 15 cases listed below (chosen before the runs to cover different materials,
even and odd k meshes, both evaluations of d_lP, open shell and skewed cells). Inputs, outputs
and error files of every run are in `runs/<case>_<force|stress>_dx<DX>/`; `parse_bench.py runs`
writes `runs/bench.json` and the table.

Settings: PBE, GTH pseudopotentials, k mesh 3x3x3 unless stated, EPS_SCF 1E-12, Otus (PC2),
4 runs of 32 MPI ranks per node.

## Table of all test cases

| case | system | max \|F_FD − F\| (Ha/bohr) | max \|F\| (Ha/bohr) | max \|σ_FD − σ\| (bar) | max \|σ\| (bar) |
|---|---|---|---|---|---|
| Si_k3 | Si diamond, 3x3x3 | 1.0e-08 | 0.0181 | 0.01 | 55343 |
| Si_k4_even | Si diamond, 4x4x4 (even mesh) | 1.7e-08 | 0.0168 | 0.05 | 64030 |
| Si_k3_dlP_analytic | Si, d_lP analytic | 1.0e-08 | 0.0181 | 0.01 | 55343 |
| Si_k3_dlP_quadrature | Si, d_lP by quadrature | 6.7e-09 | 0.0181 | 0.23 | 55343 |
| C_diamond_k3 | C diamond | 1.0e-08 | 0.0362 | 1.09 | 241879 |
| SiC_k3 | SiC zinc blende | 1.0e-08 | 0.0190 | 0.03 | 116726 |
| BN_cubic_k3 | cubic BN | 1.3e-08 | 0.0197 | not reached |  |
| AlP_k3 | AlP | 1.0e-08 | 0.0135 | 0.00 | 46806 |
| MgO_k3 | MgO rock salt | 2.4e-06 | 0.0075 | 0.02 | 59090 |
| LiF_k3 | LiF rock salt | not reached |  | not reached |  |
| hBN_layered_k332 | layered h-BN, 3x3x2 | not reached |  | not reached |  |
| hBN_layered_k333 | layered h-BN, 3x3x3 | 2.3e-08 | 0.0368 | 0.13 | 134698 |
| H3_open_shell_k3 | H3 chain, open shell (UKS) | 1.0e-08 | 0.0422 | 0.00 | 82891 |
| Si_acute_cell_30deg_k3 | Si, cell vectors 30 deg apart | not reached |  | not reached |  |
| Si_skewed_cell_35deg_k3 | Si, cell vectors 35 deg apart | 1.0e-08 | 0.0181 | 0.01 | 55280 |

Forces agree with finite differences to 1E-8 to 2E-8 Ha/bohr in all cases except MgO
(2.4E-6 Ha/bohr; the finite difference itself changes by that amount between DX and DX/2).
The stress tensor agrees to at most 1.1 bar.

## Cases not reached

- `BN_cubic_k3_stress`: still running when this table was written
- `LiF_k3_force`: still running when this table was written
- `LiF_k3_stress`: still running when this table was written
- `hBN_layered_k332_force`: aborts by design: E^EXX needs at least 4 k-points per direction on even meshes
- `hBN_layered_k332_stress`: same abort
- `Si_acute_cell_30deg_k3_force`: SCF does not converge (no band gap in this cell)
- `Si_acute_cell_30deg_k3_stress`: same
