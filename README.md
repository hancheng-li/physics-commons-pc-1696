# PC-1696 | Weak gravity with Abelian Chern–Simons couplings

[Physics Commons problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-001696/) · [Formulation and proofs](proof.md) · [PDF](output/pdf/PC-1696.pdf) · [Work log](log.md)

A proposed mixed WGC for $C_{d-4}^a\wedge F^I\wedge F^J$ in four or at least seven dimensions tests which strings may support the magnetic convex hull. Their inflow matrices must admit positive semidefinite left and right level matrices whose combined charge-to-mass region fits inside the bulk particle hull. At zero mixing the usual independent tests remain.

**What is proved.** Full-rank chiral spectral flow with a physical closed-string lift implies the proposed constraint. A semidefinite test eliminates unknown levels. Sharp projected bounds include $h_1 h_2\ge |K_{12}|/(2\pi T)$ for a retained string with a purely off-diagonal two-photon anomaly, where $h_i=\sup|q_i|/m$. KK and winding states saturate it at every radius. An explicit trial spectrum passes the ordinary tests and fails the mixed one. The 4D instanton and string targets are parametric unless specified independently. Section 7 gives a second conditional check using calibrated geometry on K3. Extension beyond the proved hypotheses is conjectural. The result addresses the formulation request in a specified domain.

**Prior work.** The [WGC review](https://arxiv.org/pdf/2201.08380), [WGC mixing](https://arxiv.org/pdf/2202.04655) and [axion strings](https://arxiv.org/pdf/2108.11383) motivate the question. [Multi-axion symmetries](https://arxiv.org/pdf/2606.26004) address breaking scales. [Spectral flow](https://arxiv.org/pdf/1606.08437), [dimensional reduction](https://arxiv.org/pdf/1509.06374) and the lectures by [Peet](https://arxiv.org/pdf/hep-th/0008241) and [Mohaupt](https://arxiv.org/pdf/hep-th/0004098) supply string inputs. The K3 calculation uses [Witten on dimensional reduction](https://arxiv.org/pdf/hep-th/9503124), [Cherkis and Schwarz](https://arxiv.org/pdf/hep-th/9703062), [the eleven-dimensional cubic term](https://arxiv.org/pdf/hep-th/9609122), [brane tensions](https://arxiv.org/pdf/hep-th/9607011) and [Bryan and Leung, Proposition 3.1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/60/583-2000_Enumerative_geometry_of_K3__modular_form_JAMS.pdf#page=9). The proof gives exact locations.

**Reproduction.** Physics Commons specifies expert review and provides no checker. Read equations (1)–(7) in [proof.md](proof.md). Run these optional exact-arithmetic regression checks using Python 3 without external packages.

~~~sh
python3 -I verify.py
~~~

The checks cover the scalar inversion, compactification identities, spectral-diameter examples and trial spectra. They supplement the analytic proofs. Materials prepared using a Codex research agent, web and arXiv search, INSPIRE, Python and pypdf.
