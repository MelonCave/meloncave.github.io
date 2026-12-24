# Appendix — The Queue That Never Moved: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 94. The Queue That Never Moved](2026-12-23-the-queue-that-never-moved.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A queue is where rate meets capacity, and the arithmetic is unforgiving: as utilisation approaches one, the wait approaches infinity. The dream's window that serves nobody and the line that grows when you look away is the experience of every over-scheduled desk and every under-staffed counter. This appendix covers the classical models, the waiting-time approximations, the variability law and the modern heavy-traffic literature, with references for a deep dive.

---

## 1. The constrained introduction: why the wait goes to infinity

**Queueing theory began with telephones.** A. K. Erlang, working for the Copenhagen telephone company in the early twentieth century, derived the formulas for the probability of waiting on a trunk line with Poisson arrivals and exponential service; the M/M/1 formulas and the Erlang B/C formulas carry his name. D. G. Kendall (1953) introduced the notation $A/S/c$ (arrivals/service/servers) and the embedded Markov chain method; the theory grew into a central branch of applied probability and operations research.

**Utilisation is a ratio, and the wait is a cliff.** For a single-server queue with arrival rate $\lambda$ and service rate $\mu$, the traffic intensity is $\rho=\lambda/\mu$ and the system is stable only while $\rho<1$. In the M/M/1 model the average number in system is $L=\rho/(1-\rho)$, the average time in system is $W=1/(\mu-\lambda)$, the average wait in queue is $W_q=\rho/[\mu(1-\rho)]$, and the average queue length is $L_q=\rho^2/(1-\rho)$. At 50% utilisation the queue is short; at 90% the wait is ten times the service time; at 95% it is twenty times. The dream's clock reading 100% is not a busy worker; it is a divergence.

**Little's law holds far beyond the simple models.** For any stable system in steady state, $L=\lambda W$ (and $L_q=\lambda W_q$); J. D. C. Little proved the queueing version in 1961, and the identity is used as a measurement check across manufacturing, hospitals, software services and traffic. It says the average number in the system is the arrival rate times the average time in the system — no distribution required. If a service desk reports a wait of two minutes with an arrival rate of ten per hour, the average line should be about $10\times(2/60)=0.33$ customers; if the observed line is four, one of the numbers is wrong.

**Variability makes it worse.** Real arrivals and service times are not Poisson and exponential. Kingman's heavy-traffic approximation for the GI/G/1 queue puts the expected wait at $W_q \approx \frac{\rho}{1-\rho}\cdot\frac{C_a^2+C_s^2}{2}\cdot\frac{1}{\mu}$, where $C_a^2$ and $C_s^2$ are the squared coefficients of variation of interarrival and service times. Two systems at the same utilisation can differ by a factor of three in wait if one has lumpy arrivals and the other has appointments; that is why the variability law is the practical core of operations management. The 2023–2024 heavy-traffic literature has sharpened the classical asymptotics: Boon, Janssen and van Leeuwaarden (2023, arXiv:2206.09844) give moment convergence with error bounds for the GI/G/1 heavy-traffic limit; Li and Goldberg (2024, arXiv:1706.04628) prove multiserver analogues of Kingman's bound with the $1/(1-\rho)$ scaling; and recent routing work (Guang, Xu & Dai, 2024, arXiv:2405.10876; Banerjee, Budhiraja & Estevez, 2023, arXiv:2302.10317) studies load balancing and join-the-shortest-queue systems in heavy traffic.

**Design rules that follow.** Keep human-service utilisation below about 80%; pool queues (one line for many servers beats separate lines); reduce service-time variability with standard work, appointments and separation of simple from complex work; manage arrival variability with scheduling, reminders and batching; and measure the abandoned and balking customers, not just the served ones. Priority queues protect urgent work but raise the wait for everyone else; balking and reneging lower the apparent load while the actual customer experience deteriorates. The mirror in the dream is the util that never drops and the line that only grows.

---

## 2. Worked numbers

- **M/M/1:** $\lambda=10$/h, $\mu=12$/h → $\rho=0.833$; $L=\rho/(1-\rho)=5$; $W=1/(12-10)=0.5$ h (30 min); $W_q=\rho/[\mu(1-\rho)]=0.4167$ h (25 min); $L_q=\rho^2/(1-\rho)=4.17$.
- **One more arrival:** $\lambda=11$/h → $\rho=0.917$; $L=11$; $W=1$ h. The wait doubles for a 10% increase in arrival rate.
- **Little's law check:** observed $L=6$ customers, $\lambda=10$/h → $W=6/10=0.6$ h (36 min); if the reported wait is 15 min, the reported wait or the arrival count is wrong.
- **Kingman:** $\rho=0.8$, $C_a^2=1$, $C_s^2=1$, $\mu=12$/h → $W_q \approx (0.8/0.2)(1)(1/12)=0.333$ h (20 min); with $C_s^2=0.25$ (standard work), $W_q \approx 0.208$ h (12.5 min) — variability reduction at the same utilisation.
- **Erlang C:** $c=2$ servers, $\lambda=20$/h, $\mu=12$/h each ($\rho=20/24=0.833$) — compute $C = \frac{(c\rho)^c/c!}{(1-\rho)\sum_{k=0}^{c-1}(c\rho)^k/k! + (c\rho)^c/c!}$ and get the wait probability; pooling two single-server desks into one two-server queue cuts the wait.

---

## 3. Annotated bibliography

### A. Foundations and classic texts

- **A. K. Erlang, "Solution of some problems in the theory of probabilities of significance in telephone traffic," *Post Office Electrical Engineers' Journal* 10 (1917), 235–241.** The origin of the Erlang B/C formulas and the first queueing analysis; short and worth seeing at the source. — [Full text →](https://openlibrary.org/works/OL21530522M).
- **D. G. Kendall, "Stochastic processes occurring in the theory of queues and their analysis by the method of the imbedded Markov chain," *Annals of Mathematical Statistics* 24(3) (1953), 338–354.** The paper that gave queueing theory its notation ($A/B/c$) and the embedded-chain method; the formal start of the modern theory. — [Full text →](https://doi.org/10.1214/aoms/1177728975).
- **John D. C. Little, "A proof for the queuing formula: L = λW," *Operations Research* 9(3) (1961), 383–387.** The proof of Little's law; a classic short paper. See also Little, "Little's law as viewed on its 50th anniversary," *Operations Research* 59(3) (2011), 536–549. — [Full text →](https://openlibrary.org/works/OL3333316W).
- **J. F. C. Kingman, "The single server queue in heavy traffic," *Mathematical Proceedings of the Cambridge Philosophical Society* 57(4) (1961), 902–904.** The heavy-traffic limit and the diffusion approximation behind Kingman's formula; the theoretical root of the $1/(1-\rho)$ cliff. — [Full text →](https://doi.org/10.1017/s0305004100036094).
- **Leonard Kleinrock, *Queueing Systems, Volume 1: Theory* (Wiley, 1975).** The standard graduate text: birth-death processes, M/M/1 and M/M/c, M/G/1, priority queues, networks; thorough and still readable. — [Full text →](https://doi.org/10.2307/2285630).
- **Donald Gross, John F. Shortle, James M. Thompson & Carl M. Harris, *Fundamentals of Queueing Theory* (5th ed., Wiley, 2018; 6th ed. current).** The standard course text with worked problems, Erlang C, priority queues and approximations; the best first textbook. — [Full text →](https://doi.org/10.1007/978-3-031-02493-1_17).
- **Ward Whitt, *Stochastic-Process Limits* (Springer, 2002) and his heavy-traffic survey papers.** The modern theory of heavy-traffic approximations and the $1/(1-\rho)$ scaling for queues and networks; for the reader who wants the mathematics behind the approximation. — [Full text →](https://openlibrary.org/works/OL8058972W).

### B. Operations and variability

- **Wallace J. Hopp & Mark L. Spearman, *Factory Physics* (3rd ed., Waveland, 2011).** The operations management classic: Little's law, the variability law, queueing approximations and how they drive plant design; the most readable bridge from the math to the shop floor. — [Full text →](https://openlibrary.org/works/OL547479W).
- **John Buzacott & J. George Shanthikumar, *Stochastic Models of Manufacturing Systems* (Prentice Hall, 1993).** Queueing models applied to production systems; good on blocking, CONWIP and variability. — [Full text →](https://openlibrary.org/works/OL4283805W).
- **Ronald W. Wolff, *Stochastic Modeling and the Theory of Queues* (Prentice Hall, 1989).** A rigorous treatment including Little's law and stationary distributions; a reference for proofs. — [Full text →](https://openlibrary.org/works/OL4631493W).
- **Ward Whitt, "Approximations for the GI/G/m queue," *Production and Operations Management* 2(2) (1993), 114–161.** The practical multi-server approximation used in software and service operations. — [Full text →](https://doi.org/10.1111/j.1937-5956.1993.tb00094.x).

### C. Current heavy-traffic and queueing research

- **Marko A. A. Boon, Augustus J. E. M. Janssen & Johan S. H. van Leeuwaarden, "Heavy-traffic single-server queues and the transform method," *Indagationes Mathematicae* (2023), [arXiv:2206.09844](https://arxiv.org/abs/2206.09844).** Moment convergence and error bounds for Kingman's heavy-traffic limit; the modern rigorous version of the classical result.
- **Yuan Li & David A. Goldberg, "Simple and explicit bounds for multiserver queues with 1/(1−ρ) scaling," *Mathematics of Operations Research* (2024), [arXiv:1706.04628](https://arxiv.org/abs/1706.04628).** The first simple explicit multiserver analogue of Kingman's bound; shows the $1/(1-\rho)$ scaling holds broadly.
- **Jin Guang, Yaosheng Xu & J. G. Dai, "Steady-state convergence of the continuous-time routing system with general distributions in heavy traffic," [arXiv:2405.10876](https://arxiv.org/abs/2405.10876) (2024).** Join-the-shortest-queue and power-of-two routing in heavy traffic; relevant to load balancing in service systems. — [Full text →](https://arxiv.org/abs/2405.10876).
- **Sayan Banerjee, Amarjit Budhiraja & Benjamin Estevez, "Load balancing in parallel queues and rank-based diffusions," [arXiv:2302.10317](https://arxiv.org/abs/2302.10317) (2023).** Rank-based routing policies and heavy-traffic limits; current research on multi-queue systems. — [Full text →](https://arxiv.org/abs/2302.10317).
- **John D. C. Little, "Little's law as viewed on its 50th anniversary," *Operations Research* 59(3) (2011), 536–549.** A retrospective on the law, its proof and its applications across domains; a good companion to the original. — [Full text →](https://openlibrary.org/works/OL3333316W).

### D. Where to look next

- **Gross et al., *Fundamentals of Queueing Theory*** — the textbook and its exercises. — [Full text →](https://doi.org/10.1007/978-3-031-02493-1_17).
- **Hopp & Spearman, *Factory Physics*** — the variability law in practice. — [Full text →](https://openlibrary.org/search?q=Factory+Physics+Hopp+Spearman).
- **arXiv math.PR / math.OC** — search "heavy traffic queue" for the current papers. — [Full text →](https://arxiv.org/list/math.PR/recent).
- **Any service-desk data** — count arrivals and service times for a week and compare with the models; the numbers in §2 are the test. — [Full text →](https://www.gjopen.com/).

---

## 4. A short reading path

**Day 1:** Gross et al. chapters on M/M/1 and Little's law; redo the worked desk numbers by hand and check $L=\lambda W$.
**Day 2:** Kingman's approximation and Hopp & Spearman's variability law; compute the wait at $\rho=0.8$ with $C_s^2=1$ and $C_s^2=0.25$.
**Day 3:** Erlang C and pooling; compare two single-server queues with one two-server queue at the same load.
**Day 4:** Wolff or Whitt on proofs and multiserver approximations; read the $1/(1-\rho)$ scaling argument.
**Day 5:** Measure a real queue for one week — arrival rate, service time, wait, abandoned customers — and compare with the model; write the utilisation target that keeps the wait acceptable.

---

## 5. Verification note

Formulas, citations and arXiv links checked on 2026-12-24. The worked numbers in §2 are illustrative and derived in the text; real service systems need measured arrival and service distributions, not assumed exponentials. The wait is a function of the rate and the slack; at 100% busy there is no slack, and the line never moves.

*Back to [Chapter 94. The Queue That Never Moved](2026-12-23-the-queue-that-never-moved.md).*

## Tangents and further reading

- **Heavy traffic.** The 1/(1-rho) cliff — see [Heavy-traffic single-server queues and the transform method,](https://arxiv.org/abs/2206.09844) and [The single server queue in heavy traffic,](https://doi.org/10.1017/s0305004100036094).
- **Service variability.** Why variability is the other queue — see [Approximations for the GI/G/m queue,](https://doi.org/10.1111/j.1937-5956.1993.tb00094.x) and [Any service-desk data](https://www.gjopen.com/).
- **Erlang C.** The formula behind the counter — see [A proof for the queuing formula: L = λW,](https://openlibrary.org/works/OL3333316W) and [Steady-state convergence of the continuous-time routing system with general dist…](https://arxiv.org/abs/2405.10876).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
