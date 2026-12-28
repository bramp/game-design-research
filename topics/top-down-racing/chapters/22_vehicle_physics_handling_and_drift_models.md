[← Topic Index](../README.md) | [← Previous](./21_new_star_gp.md) | [Next →](./23_camera_systems_screen_edge_and_track_readability.md)

# Chapter 4: 2D & 2.5D Vehicle Physics, Tire Grip, Drift Feel & Collision Engineering

Vehicle handling is the load-bearing contract of every top-down, isometric, and arcade racing game. Removing the chase-camera horizon strips players of conventional cockpit cues—hood pitch under braking, roll into camber, and longitudinal depth foreshortening—forcing lateral slip, yaw authority, surface drag, and barrier impacts to communicate vehicle state almost purely through planar kinematics, skidmarks, particles, shadows, and steering responsiveness. A handling flaw that hides inside a noisy 3D chase camera becomes glaring from overhead: naive Coulomb friction produces ice-skating cars, unbuffered rigid-body impulses turn hairpin grazes into pinball ricochets, and segmented tile walls snag bumpers with fatal ghost collisions.

This chapter dissects the full engineering stack behind convincing 2D and 2.5D vehicle feel. Section 1 contrasts kinematic velocity-damping arcade models with the dynamic single-track (bicycle) model and Pacejka Magic Formula, evaluating low-speed singularities and designer controllability. Section 2 derives forward-versus-lateral velocity decomposition, orthogonal impulse clamping, drift retention, and counter-steer assists. Section 3 bridges planar tire forces to longitudinal and lateral weight transfer, Scandinavian Flick initiation, and the structural divide between discrete hop-drift state machines (*Super Mario Kart*) and continuous slip-angle models (*Absolute Drift*, *art of rally*, *Circuit Superstars*). Section 4 extends the plane into 2.5D via fake-Z ballistics, raycast suspension springs, and articulated trailer physics (*Super Skidmarks*). Section 5 diagnoses and solves wall-sticking, bounce loops, and spin-lock. Section 6 supplies normalized surface friction and archetype tuning matrices, and Section 7 synthesizes a deterministic fixed-timestep simulation pipeline.

---

## 1. Kinematic Velocity-Damping Models vs. Dynamic Bicycle & Pacejka Magic Formula

Game vehicle engineers operate along a spectrum stretching from pure geometric steering rules to semi-empirical tire simulations. Selecting the right point on this spectrum depends on platform input fidelity (digital keyboard taps versus analog triggers), simulation tick rate, designer tuning budget, and whether emergent loss-of-control serves or undermines the core fantasy ([Young, 2019](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)).

### 1.1 Kinematic Bicycle & Velocity-Damping Arcade Models

Beginners building top-down racers routinely make two fatal errors: rotating a sprite around its geometric center regardless of speed (allowing a parked car to pirouette in place), or pointing the velocity vector instantaneously along the heading vector (producing a slot-car glued to rails). The canonical arcade fix derives from the two-wheel **kinematic bicycle model**, widely popularized in indie pipelines via Marco Monster's foundational reference ([Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)), the *Engineering .NET* steering formulation ([Engineering .NET, 2010](http://engineeringdotnet.blogspot.com/2010/04/simple-2d-car-physics-in-games.html)), and Godot's standard top-down recipe ([KidsCanCode, n.d.](https://kidscancode.org/godot_recipes/4.x/2d/car_steering/)).

Rather than solving tire shear forces, the kinematic displacement algorithm advances a virtual front and rear axle separated by wheelbase `L` along the vehicle heading `ψ` and front steering angle `δ_f`:

$$
\begin{aligned}
\dot{x} &= v \cos(\psi + \beta) \\
\dot{y} &= v \sin(\psi + \beta) \\
\dot{\psi} &= \frac{v}{l_r} \sin(\beta) \\
\dot{v} &= a, \qquad \beta = \arctan\!\left(\frac{l_r}{l_f + l_r} \tan(\delta_f)\right)
\end{aligned}
$$

Here `l_f` and `l_r` denote distances from the center of gravity (CG) to the front and rear axles (`L = l_f + l_r`), `v` is scalar speed, and `β` is the kinematic sideslip angle at the CG ([Kong et al., 2015](https://nuhuo08.github.io/control/IV_KinematicMPC_jason.pdf)). Notice the critical geometric property: yaw rate scales linearly with `v`, guaranteeing that steering at rest yields zero rotation. In the *KidsCanCode* implementation, this equation simplifies to moving the rear wheel point along `v` by `dt` and the front wheel point along `v` rotated by `δ_f`, then computing `new_heading = normalize(front_wheel - rear_wheel)` ([KidsCanCode, n.d.](https://kidscancode.org/godot_recipes/4.x/2d/car_steering/)). Checking the sign of the dot product between `new_heading` and normalized velocity distinguishes forward motion from reverse so reverse acceleration aligns with `-new_heading` rather than fighting the heading vector.

To eliminate the rigid "train-on-rails" sensation without introducing full rigid-body torques, arcade kinematic models insert **velocity-direction damping** (traction blending) controlled by a speed threshold:

$$
\mathbf{v}_{k+1} = \operatorname{lerp}\!\left(\mathbf{v}_k,\; \hat{\mathbf{h}}_{k+1}\,\lVert\mathbf{v}_k\rVert,\; \operatorname{clamp}\!\left(k_{\text{tract}}(v)\,\Delta t,\;0,\;1\right)\right)
$$

When speed sits below `slip_speed`, a high gain (`traction_slow`, e.g., `10.0`) snaps the velocity vector rapidly toward the new heading; above `slip_speed`, dropping the gain (`traction_fast`, e.g., `2.5`) allows the car to carry residual momentum sideways through hairpins, producing readable tail slides ([KidsCanCode, n.d.](https://kidscancode.org/godot_recipes/4.x/2d/car_steering/)). Strictly speaking, frame-rate-independent exponential smoothing should replace raw `k * dt` linear interpolation with `1 - exp(-k * dt)` whenever timestep varies, though fixed-timestep loops equalize the two up to constant rescaling.

Crucially, the kinematic bicycle model possesses two underappreciated engineering strengths validated outside games. In field experiments comparing open-loop prediction errors on a real Hyundai Azera (`L = 2.843` m, `l_f = 1.105` m, `l_r = 1.738` m) driven at 13.8 m/s mean speed on Hyundai's California Proving Grounds winding track, Kong et al. (2015) demonstrated that the kinematic model suffers **no low-speed singularity**—allowing clean operation down to `v = 0`—and, counterintuitively, achieved *lower* error when discretized at a coarser Euler step (`0.20` s vs `0.10` s): at 4 steps (`800` ms horizon), mean position error fell from `0.40 ± 0.19` m to `0.33 ± 0.13` m (a 17% reduction), approaching the linear-tire dynamic model's `0.27 ± 0.06` m ([Kong et al., 2015](https://nuhuo08.github.io/control/IV_KinematicMPC_jason.pdf)). Forward Euler truncation slightly widens turning arcs, mimicking front-axle understeer slip. For pure arcade racers—and for fast AI path-following controllers—a velocity-damped kinematic model delivers rock-solid predictability with only two geometric parameters (`l_f`, `l_r`). Its failure mode appears at high lateral accelerations (Kong et al. recorded centerline error growing from `0.41` m at `10` m/s to `1.08` m at `15` m/s on a sinusoidal path) and in multiplayer contact physics, where velocity overrides must coexist with external collision impulses.

### 1.2 Longitudinal Force Equilibrium & Self-Limiting Top Speed

Even arcade cars feel wooden if speed is clamped by a hard `min(speed, maxSpeed)` ceiling. Marco Monster's longitudinal formulation—widely ported into lightweight 2D engines such as Spacejack's MIT-licensed JavaScript `carphysics2d` ([Spacejack, n.d.](https://github.com/spacejack/carphysics2d))—eliminates hard caps through negative feedback between engine drive, quadratic aerodynamic drag, and linear rolling resistance ([Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)):

$$
\begin{aligned}
\mathbf{F}_{\text{traction}} &= \hat{\mathbf{u}}\,\frac{T_{\text{engine}}(\text{RPM}) \cdot x_g \cdot x_d \cdot \eta}{R_w} \\
\mathbf{F}_{\text{drag}} &= -C_{\text{drag}}\,\mathbf{v}\,\lVert\mathbf{v}\rVert, \qquad C_{\text{drag}} = \tfrac{1}{2}\,C_d\,A\,\rho \\
\mathbf{F}_{\text{rr}} &= -C_{\text{rr}}\,\mathbf{v} \\
\mathbf{F}_{\text{long}} &= \mathbf{F}_{\text{traction}} + \mathbf{F}_{\text{drag}} + \mathbf{F}_{\text{rr}}
\end{aligned}
$$

Using Monster's Corvette C5 reference (`C_d = 0.30`, frontal area `A = 2.2` m², air density `ρ = 1.29` kg/m³), aerodynamic drag evaluates to `C_drag ≈ 0.4257`. Because real rolling resistance equals aerodynamic drag near `100` km/h (`~30` m/s), Monster estimates `C_rr ≈ 30 * C_drag ≈ 12.8` (explicitly noting this constant requires tuning per game) ([Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)). Below `30` m/s, linear resistance dominates; above `30` m/s, quadratic drag rises sharply until total resistance equals `F_traction` (at `37` m/s in Monster's plotted example), producing smooth asymptotic acceleration into top speed without clamping spikes. Downshifting or hitting a slipstream immediately shifts equilibrium without special-case cap math.

When simulating discrete wheel rotation rate `ω_w` to drive engine RPM and burnout wheelspin, longitudinal force derives from the **slip ratio** `κ_sr`:

$$
\kappa_{\text{sr}} = \frac{\omega_w R_w - v_x}{\lvert v_x \rvert}
$$

Zero slip ratio represents free rolling, `-1` indicates locked brakes moving forward, and positive values represent wheelspin (typically peaking in longitudinal traction around `~6%` slip before falling off) ([Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)). Notice the divide-by-zero hazard when `v_x → 0`; Hamish Young highlights a robust production guard that determines slide sign from `v_x` whenever `|ω_w| < ε` and clamps longitudinal force so friction never reverses wheel direction within a single step ([Young, 2019](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)).

### 1.3 Dynamic Bicycle Model & The Low-Speed Singularity

When a top-down racer needs genuine understeer, oversteer, power-on drift balance, and believable yaw inertia, engineers upgrade to the **dynamic single-track (bicycle) model** (collapsing left/right tires onto front and rear axle equivalents while neglecting roll/pitch kinematics in the planar solve) ([Kong et al., 2015](https://nuhuo08.github.io/control/IV_KinematicMPC_jason.pdf); [Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)). In the body-fixed reference frame (`v_x` forward, `v_y` right/lateral, `ψ_dot = ω` yaw rate):

$$
\begin{aligned}
\dot{v}_x &= \omega v_y + a_x \\
\dot{v}_y &= -\omega v_x + \frac{1}{m}\!\left(F_{y,f}\cos\delta_f + F_{y,r}\right) \\
\dot{\omega} &= \frac{1}{I_z}\!\left(l_f F_{y,f}\cos\delta_f - l_r F_{y,r}\right)
\end{aligned}
$$

(Note: Kong et al. write a factor of `2` multiplying single-tire forces `F_c,f`, `F_c,r` to aggregate both wheels per axle; writing `F_y,f`, `F_y,r` as total axle lateral forces unifies two-wheel and four-wheel layouts seamlessly.) Inertial world positions rotate via `X_dot = v_x cos ψ - v_y sin ψ` and `Y_dot = v_x sin ψ + v_y cos ψ` ([Kong et al., 2015](https://nuhuo08.github.io/control/IV_KinematicMPC_jason.pdf)). The dynamic model couples directly to tire **slip angles**—the angle between each wheel's pointing direction and its actual contact-patch velocity vector:

$$
\begin{aligned}
\alpha_f &= \arctan\!\left(\frac{v_y + \omega l_f}{\lvert v_x \rvert}\right) - \delta_f\,\operatorname{sgn}(v_x) \\
\alpha_r &= \arctan\!\left(\frac{v_y - \omega l_r}{\lvert v_x \rvert}\right)
\end{aligned}
$$

For small angles below the adhesion peak (`~3°–8°` depending on compound and load), lateral force scales linearly with slip angle: `F_y,i = -C_α,i * α_i`, where `C_α` is cornering stiffness ([Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html); [Kong et al., 2015](https://nuhuo08.github.io/control/IV_KinematicMPC_jason.pdf)). Here `m` is chassis mass and `I_z` is yaw moment of inertia.

However, every dynamic bicycle implementation confronts the **low-speed singularity**: as `|v_x| → 0`, the denominator inside `atan2(v_y ± ω*l, |v_x|)` vanishes, causing tiny numerical lateral perturbations to swing `α` instantaneously between `±90°`, firing full cornering force backward and forward and vibrating parked cars endlessly ([Kong et al., 2015](https://nuhuo08.github.io/control/IV_KinematicMPC_jason.pdf)). Production engines eliminate this singularity through three complementary techniques: (1) adding a smooth regularization floor `sqrt(v_x^2 + ε_v^2)` with `ε_v ≈ 0.5–1.5` m/s inside the slip-angle denominator; (2) clamping tire impulse to the exact momentum required to zero lateral velocity (`m * v_lat / dt`); and (3) cross-fading to a damped kinematic/Coulomb holding model whenever total speed falls below `~1.0` m/s.

### 1.4 Pacejka Magic Formula vs. Authored 3-Phase Tire Curves

For peak realism across wide slip regimes, automotive engineers and hardcore simulators turn to **Hans B. Pacejka's Magic Formula**, introduced with Bakker and Nyborg (SAE 870421, 1987) and formalized across decades of Delft University tire research ([Pacejka Overview, Wikipedia](https://en.wikipedia.org/wiki/Hans_B._Pacejka); [MathWorks, n.d.](https://www.mathworks.com/help/sdl/ref/tiremagicformula.html)). Called "Magic" because its trigonometric form lacks first-principles physical derivation while fitting empirical tire-rig curves remarkably tightly, the **Simplified Magic Formula** accepts four dimensionless coefficients (`B`, `C`, `D`, `E`) and vertical normal load `F_z`:

$$
F(x) = F_z \, D \sin\!\Big(C \arctan\!\big(Bx - E\,(Bx - \arctan(Bx))\big)\Big)
$$

Here `x` represents either slip ratio (percentage or normalized, yielding longitudinal force `F_x`) or slip angle (degrees or radians, yielding lateral force `F_y`), `D` sets the peak friction factor, `C` controls post-peak shape falloff (canonically `1.65` longitudinal and `1.3` lateral in Pacejka's baseline curves), `E` adjusts peak curvature (more negative produces sharper breakaway), and the product `B * C * D` defines initial cornering stiffness—the slope at zero slip ([Edy's Projects, 2011](https://www.edy.es/dev/docs/pacejka-94-parameters-explained-a-comprehensive-guide/)).

Table 1 reproduces empirical simplified longitudinal coefficients documented in Edy's Pacejka reference:

| Surface | Stiffness (`B`) | Shape (`C`) | Peak (`D`) | Curvature (`E`) | Qualitative Breakaway Character |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Dry Tarmac** | `10.0` | `1.9` | `1.00` | `0.97` | Steep rise, high peak grip, abrupt drop near limit |
| **Wet Tarmac** | `12.0` | `2.3` | `0.82` | `1.00` | Sharp initial response, ~18% lower peak, unforgiving falloff |
| **Snow** | `5.0` | `2.0` | `0.30` | `1.00` | Soft slip onset, low peak force, wide slide envelope |
| **Ice** | `4.0` | `2.0` | `0.10` | `1.00` | Very shallow stiffness, extreme slip angles, minimal recovery |

*Source: Empirical simplified longitudinal Magic Formula coefficients compiled in [Edy's Projects (2011)](https://www.edy.es/dev/docs/pacejka-94-parameters-explained-a-comprehensive-guide/) from MathWorks documentation. Note that units of slip (`%` vs. radians) must match the fitted `B` coefficient.*

While Pacejka's simplified equation takes four numbers, full **Pacejka '94** expands into `b_0–b_13` (14 longitudinal parameters) and `a_0–a_17` (18 lateral parameters) accounting for load sensitivity, horizontal/vertical shifts, and camber—with mixed units (`kN` for `F_z` alongside `N` output, and `deg` vs `%`) and closely guarded manufacturer datasets that indie studios cannot easily obtain ([Edy's Projects, 2011](https://www.edy.es/dev/docs/pacejka-94-parameters-explained-a-comprehensive-guide/); [Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)).

Even with real data, Hamish Young's GDC 2019 postmortem of *Just Cause 4* (Avalanche Studios) delivers a decisive engineering critique of raw Magic Formula curves in arcade and simcade games ([Young, 2019](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)):
1. **Unreliable transients at 30–60 Hz on gamepads**: Real tire load sensitivity causes sharp grip oscillations that feel unpredictable without force-feedback steering wheels.
2. **Excessive braking understeer**: Real tires saturate under trail braking and refuse to rotate cleanly without expert planning—hostile to casual play.
3. **Opaque tuning**: Adjusting `b_6` or `a_4` couples peak amplitude, slip position, and stiffness unpredictably; designers cannot intuitively move "peak grip" without distorting breakaway sharpness.

Avalanche replaced Magic Formula equations with **hand-authored 3-phase piecewise curves**—explicitly placing `Zero → Peak → Saturated` control points for both slip ratio and slip angle—and multiplied the curve output directly by `Grip * WheelLoad * TimeStep` ([Young, 2019](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)). For almost all top-down and isometric racers below hardcore sim fidelity, replacing Pacejka '94 with normalized 3-point Hermite/spline lookup curves yields identical physical expressiveness (progressive breakaway, controllable saturated slides, predictable peak slip) at a fraction of the tuning cost.

| Modeling Paradigm | Core State & Inputs | Low-Speed Stability | Drift Authenticity | Tuning Ergonomics | Best-Fit Genre Lane |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Kinematic + Velocity Lerp** | `x, y, ψ, v`, `δ_f`, `L` | Perfect (`v = 0` safe) | Stylized (tunable slide) | Very high (4–6 knobs) | Kart, mobile touch, hyper-arcade |
| **2D Single-Body + Lat Clamp** | Rigid body `m, I_z, v, ω` | Good (with impulse clamp) | Moderate–High | High (6–10 knobs) | Party shunt, retro combat, twin-stick |
| **Dynamic Bicycle + 3-Phase Curve** | `v_x, v_y, ω`, load `W_f/W_r`, `α_f/α_r` | Requires `ε_v` guard | High (flick, oversteer) | High (visual splines) | Simcade motorsport, top-down rally |
| **4-Wheel + Pacejka '94** | Full 4-corner `W_ij`, camber, `ω_ij` | Fragile without substepping | Very high (authentic peak) | Low (30+ coupled coeffs) | Hardcore overhead sims / telemetry toys |

---

## 2. Lateral Friction, Slip-Angle Curves, Velocity Decomposition & Counter-Steer Assist

Dropping a rectangular rigid body into Box2D, PhysX, or Godot's `RigidBody2D` with zero gravity and driving it forward immediately exposes why off-the-shelf 2D physics engines cannot simulate cars out of the box. Standard contact friction is **isotropic** (resisting motion equally in every planar direction) and only operates between colliding fixtures, leaving a top-down vehicle floating on frictionless ice if ground contact is absent, or dragging straight along its velocity vector regardless of wheel angle if linear damping is raised. Convincing tires demand **anisotropic friction**—near-zero rolling drag forward, high shear resistance laterally.

### 2.1 Forward-vs-Lateral Velocity Decomposition & Orthogonal Impulse Clamping

The industry-standard 2D rigid-body solution, canonized by *iforce2d*'s Box2D top-down car architecture ([iforce2d, 2014](https://www.iforce2d.net/b2dtut/top-down-car)), projects each wheel's (or chassis') world velocity `v` onto the tire's local orthonormal basis: forward unit vector `u_fwd` and rightward normal `u_right`.

$$
\begin{aligned}
\mathbf{v}_{\text{fwd}} &= (\mathbf{v} \cdot \hat{\mathbf{u}}_{\text{fwd}})\,\hat{\mathbf{u}}_{\text{fwd}} \\
\mathbf{v}_{\text{lat}} &= (\mathbf{v} \cdot \hat{\mathbf{u}}_{\text{right}})\,\hat{\mathbf{u}}_{\text{right}}
\end{aligned}
$$

To eliminate sideways sliding completely, a single step impulse cancels the tire's lateral momentum: `J_lat_raw = m * (-v_lat)`. As *iforce2d* observes, applying `J_lat_raw` unclamped makes a vehicle stick "like glue"—turning corners with slot-car sterility ([iforce2d, 2014](https://www.iforce2d.net/b2dtut/top-down-car)). Allowing controlled skidding requires clamping the impulse magnitude to a maximum tire-road grip budget `J_max`, scaled by the current surface friction modifier `μ_surf`:

$$
\mathbf{J}_{\text{lat}} = \begin{cases}
-m\,\mathbf{v}_{\text{lat}}, & \text{if } m\lVert\mathbf{v}_{\text{lat}}\rVert \le \mu_{\text{surf}}\,J_{\max} \\[6pt]
-\mu_{\text{surf}}\,J_{\max}\,\dfrac{\mathbf{v}_{\text{lat}}}{\lVert\mathbf{v}_{\text{lat}}\rVert}, & \text{otherwise}
\end{cases}
$$

In *iforce2d*'s unnormalized single-tire Box2D testbed (`density = 1`, `0.5 × 1.25` box half-extents), lowering `J_max` shifted feel dramatically across three qualitative regimes: `3.0` yielded barely perceptible high-speed skid, `2.0` evoked wet asphalt, and `1.0` slid like a speedboat on water ([iforce2d, 2014](https://www.iforce2d.net/b2dtut/top-down-car)). When four independent `TDTire` bodies were welded/revolute-jointed to a heavier chassis (`8`-vertex polygon, `density = 0.1`), *iforce2d* explicitly noted a classic tuning pitfall: uniform per-tire impulses produced a chassis "too drifty to feel like it's on a tarmac road," requiring distinct front and rear tire characteristics and speed-dependent scaling to stabilize corner exits ([iforce2d, 2014](https://www.iforce2d.net/b2dtut/top-down-car)).

Two subtle numerical bugs break naive implementations of this clamping pattern:
1. **Force-driven sign-flip divergence**: When using continuous forces (`ApplyForce`) rather than single-step impulses, cranking grip above real-world values (`μ > 1.5`) lets the lateral correction exceed `m * v_lat / dt`, flipping the velocity sign backward across zero and launching the car into escalating lateral oscillation ([Young, 2019](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)).
2. **Rotational lever-arm overshoot**: Applying a tire's lateral impulse at wheel offset `r` relative to the CG changes *both* linear velocity and angular velocity (`Δω = (r × J) / I_z`). Clamping only against scalar mass `m` ignores rotational compliance, causing lightweight ends of the car to kick violently sideways when grip is high. Avalanche Studios solves this explicitly by computing the **effective inertia/mass at the contact point** along the wheel's right vector `u_right` ([Young, 2019](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)):

$$
m_{\text{eff}} = \left(\frac{1}{m} + \frac{\big((\mathbf{r} \times \hat{\mathbf{u}}_{\text{right}}) \times \mathbf{r}\big) \cdot \hat{\mathbf{u}}_{\text{right}}}{I_z}\right)^{-1}, \qquad F_{\text{lat,max}} = -\left(\frac{W_i}{W_{\text{total}}}\right)\frac{m_{\text{eff}}\,v_{\text{lat}}}{\Delta t}
$$

(In pure 2D, the numerator reduces cleanly to the scalar `(r × u_right)^2 / I_z`.) Scaling by the wheel's load share `W_i / W_total` guarantees that four simultaneous tires never over-cancel chassis momentum together—an essential fix for stable high-grip asphalt racing at `30–60` Hz!

### 2.2 Continuous Drift Factor & Friction-Circle Coupling

In single-body arcade architectures that skip four separate wheel bodies, engineers achieve buttery, predictable slides using a **drift velocity retention factor** `k_drift ∈ [0, 1]` updated after applying thrust and steering torque:

$$
\mathbf{v}_{\text{next}} = \mathbf{v}_{\text{fwd}} + k_{\text{drift}}\,\mathbf{v}_{\text{lat}}
$$

Setting `k_drift = 0.0` kills all lateral velocity every step (slot car); setting `k_drift = 0.90–0.96` retains most sideways velocity across ticks while decaying it exponentially into the new heading (at `60` Hz, `k_drift = 0.92` eliminates `~99%` of unforced lateral slide in ~`0.9` seconds, whereas `k_drift = 0.97` stretches a slide past `2.5` seconds). Blending `k_drift` dynamically between `k_grip` (e.g., `0.85` at low slip angle or high front load) and `k_slide` (e.g., `0.95` while handbrake is held or lateral speed exceeds a breakaway threshold) emulates Pacejka's post-peak falloff without trig singularities.

Crucially, independent longitudinal and lateral clamps allow **super-physical combined grip**: a car can brake at `1.0 g` *and* corner at `1.0 g` simultaneously (`1.41 g` vector sum!). While some pure arcade racers intentionally permit that excess for snappy responsiveness, simcade games enforce the **friction circle (or ellipse)** so braking steals lateral grip and vice versa:

$$
\sqrt{\left(\frac{F_x}{\mu_x W_i}\right)^2 + \left(\frac{F_y}{\mu_y W_i}\right)^2} \le 1
$$

Whenever the normalized resultant exceeds `1.0`, both `F_x` and `F_y` scale down proportionally (or allocate a biased percentage to braking so lockups push the nose wide predictably). Combined-slip coupling is what makes "slow in, fast out" apex technique feel authentic in *Circuit Superstars* and *art of rally*—stomping throttle mid-drift pushes the rear ellipse past `1.0`, smoothly extending the slide rather than artificially teleporting speed upward.

### 2.3 Counter-Steer Assist, Speed-Sensitive Locks & Input Ergonomics

Why do top-down racers receive polarized reviews on controllers despite mathematically sound bicycle physics? Consider real Steam player feedback on *Circuit Superstars*: enthusiastic sim fans praise that "car physics feel genuine" and reward "proper racing techniques," yet frustrated gamepad players complain the thumbstick "behaves like an on/off switch," sending cars into spins unless they tap inputs instead of holding smooth arcs ([Circuit Superstars Steam Page, 2023](https://store.steampowered.com/app/1097130/)). That gap arises because a real driver receives steering-wheel self-aligning torque (pneumatic trail physically pulls the front wheels into the slide direction) and inner-ear yaw acceleration cues. A thumbstick or keyboard lacks both.

Criterion Games' Matthew Harris articulated the industry's canonical remedy at GDC 2018: great arcade and simcade handling rests on "a solid physical simulation with a whole lot of goodness on top"—invisible assists that translate player intent into heroic motion ([Harris, 2018](https://www.gdcvault.com/play/1025295/Vehicle-Feel-Masterclass-Balancing-Arcade)). Three lightweight layers solve gamepad/keyboard twitchiness without flattening skill ceilings:

1. **Speed-sensitive steering lock**: Attenuating maximum front steering angle `δ_max` inversely with speed prevents full-lock keyboard taps from snapping high-speed cars into instantaneous spins:
   $$
   \delta_{\max}(v) = \delta_{\text{low}} \cdot \operatorname{lerp}\!\left(1.0,\; s_{\text{hi}},\; \operatorname{clamp}\!\left(\frac{v}{v_{\text{ref}}},\;0,\;1\right)\right)
   $$
   Typical top-down values drop from `35°–42°` at parking speed down to `s_hi ≈ 0.30–0.48` (`12°–18°`) at top speed.
2. **Automatic counter-steer assist**: Adding a corrective front-wheel bias proportional to chassis sideslip angle `β` (velocity heading minus car heading) emulates physical self-aligning caster torque:
   $$
   \delta_{\text{eff}} = \operatorname{clamp}\!\left(\delta_{\text{input}} + k_{\text{cs}}\,\operatorname{clamp}(\beta,\;-\beta_{\max},\;\beta_{\max}),\;-\delta_{\text{lock}},\;\delta_{\text{lock}}\right)
   $$
   Crucially, `k_cs ∈ [0.15, 0.55]` should scale up only when player input is neutral or already steering toward the slide, tapering off when the player intentionally throws the nose *deeper* into a hairpin so agency stays intact!
3. **Angular-rate-limited input slewing & yaw damping during drift**: Passing raw digital `±1` steering through asymmetric attack/release slew rates (faster back to center than toward lock, e.g., `6.0` rad/s return vs. `3.5` rad/s turn-in) mimics human arm travel while allowing crisp flicks.

---

## 3. Weight Transfer, Pendulum Initiation & Drift Taxonomies

Two games can share identical static friction coefficients yet feel worlds apart based on **how grip dynamically migrates between front and rear axles** during corner entry, and whether drifting operates as a continuous physical equilibrium or a tokenized state machine.

### 3.1 Longitudinal & Lateral Load Transfer in a Planar World

Even when a racing game computes all motion on an `(x, y)` plane with zero vertical suspension mesh, **virtual weight transfer** must modulate axle load limits `W_f` and `W_r`. As physicist Brian Beckman explains in *The Physics of Racing, Part 1*, inertia acts through the elevated center of gravity `h_CG`, whereas braking and cornering friction forces act down at the tire contact patches (`z = 0`). The vertical offset `h_CG` creates a pitch/roll torque couple that shifts normal load forward under braking, rearward under acceleration, and outward under cornering ([Beckman, n.d.](https://www.pelicanparts.com/techarticles/physics_racing/part1.htm); [Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)):

$$
\begin{aligned}
W_f &= \frac{l_r}{L}\,m g - \frac{h_{\text{CG}}}{L}\,m a_x \\
W_r &= \frac{l_f}{L}\,m g + \frac{h_{\text{CG}}}{L}\,m a_x \\
\Delta W_{\text{lat}} &= \frac{h_{\text{CG}}}{T_{\text{track}}}\,m a_y
\end{aligned}
$$

Here `a_x` is positive during forward acceleration (and negative under braking), `a_y` is lateral acceleration, and `T_track` is left-to-right wheel spacing. Notice the magnitude of the effect in real hardware:
- In **Beckman's worked braking example** (`3,200` lb car, `50/50` distribution, `h_CG = 20` in, `L = 100` in, `1.0 g` braking), exactly `640` lb shifts off the rear axle and onto the front axle—leaving `2,240` lb front vs. `960` lb rear, a `2.33:1` grip asymmetry ([Beckman, n.d.](https://www.pelicanparts.com/techarticles/physics_racing/part1.htm)).
- In **Monster's Corvette example** (`1,500` kg, `L = 2.50` m, `h_CG = 1.0` m, `0.5 g` acceleration = `4.9` m/s²), `2,940` N shifts rearward (`W_f = 4,410` N, `W_r = 10,290` N), allowing the rear tires to hook up full throttle off the line ([Monster, 2003](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)).

Because maximum tire force scales linearly with load in simplified models (`F_max = μ * W`), braking into a corner simultaneously *increases* front turn-in bite and *unloads* the rear tires, inducing **trail-braking oversteer**. Conversely, stabbing the throttle mid-corner pushes weight rearward and unloads the front wheels, inducing **power-on understeer** (unless rear torque breaks traction first!). Feeding a low-pass-filtered `a_x` and `a_y` into `W_f`/`W_r`—with a `0.08–0.18` s filter time constant mimicking soft suspension roll/pitch lag—prevents instantaneous single-frame jerk while making chassis balance vividly palpable from overhead.

### 3.2 Handbrake Pendulum & The "Scandinavian Flick"

On loose surfaces (gravel, dirt, snow, ice) or in low-horsepower chassis unable to break traction with raw throttle, real rally drivers initiate corner rotation via the **Scandinavian flick** (pendulum turn / feint drift), popularized by Nordic rally drivers in the 1960s ([Wikipedia, Scandinavian flick](https://en.wikipedia.org/wiki/Scandinavian_flick)). The physical sequence requires four distinct states:
1. **Setup feint**: Approaching down the inside line, steer briefly *away* from the upcoming apex, storing lateral suspension compression and yaw angle.
2. **Longitudinal transfer**: Lift off throttle (and/or tap brake), pitching load forward onto the front tires while rear lateral grip drops precipitously.
3. **Pendulum snap**: Flick steering violently *into* the turn; stored spring energy, rotational momentum from the opposite-angle swing, and unloaded rear tires snap the tail outward rapidly.
4. **Catch & power exit**: Transition into opposite-lock counter-steer, release brake, and apply throttle to vector forward drive force through the apex.

Why do so many indie top-down "rally" games fail to reward the Scandinavian flick, reducing corner entry to spamming a binary handbrake button? Three architectural bugs kill pendulum physics: (a) instantly clamping angular velocity `ω` to zero when steering crosses center (destroying the stored counter-yaw momentum); (b) omitting dynamic `W_f`/`W_r` coupling (so lifting off throttle fails to lighten the rear axle); and (c) applying overly strong lateral damping regardless of slip angle (so a transient feint dissipates before turn-in arrives). Preserving residual yaw rate across zero-steering crossings and introducing a brief lift-off rear-grip decay multiplier (`0.72–0.88` on loose surfaces) makes authentic pendulum turns emerge naturally without scripted animations.

This fidelity gap drove Funselektor founder Dune Casu's transition from *Absolute Drift* (2015) to *art of rally* (2020). Though *art of rally* evolved out of *Absolute Drift*'s core physics lineage, Casu described its handling as "completely overhauled" to be more predictable and forgiving—informing his tuning directly by driving 1990s WRC cars in New Zealand and attending the DirtFish rally school to internalize real weight transfer and loose-surface learning curves ([PC Gamer, 2019](https://www.pcgamer.com/art-of-rally-is-a-stylized-racing-game-from-the-maker-of-absolute-drift/); [Team VVV, 2019](https://www.teamvvv.com/interviews/art-of-rally-gameplay-and-developer-interview/); [Funselektor, n.d.](https://www.funselektor.com/about)).

### 3.3 Discrete Hop-Drift Mini-Turbo vs. Continuous Slip-Angle Drift

Top-down and arcade racing design divides cleanly across two fundamentally incompatible drift philosophies: **discrete state-machine drifts** exemplified by Nintendo's *Super Mario Kart* (1992) lineage, and **continuous physics-driven slip-angle drifts** exemplified by *Super Skidmarks* (1995), *Absolute Drift* (2015), *art of rally* (2020), and *Circuit Superstars* (2021).

In *Super Mario Kart* and its descendants, drifting is not an emergent consequence of tire saturation—it is an explicit modal transition triggered by pressing the hop button (`L`/`R`), which visually elevates the kart momentarily, locks a fixed drift-direction arc relative to the initial steering input, and decouples steering into "tighten inside arc" versus "widen outside arc" ([Super Mario Wiki, Mini-Turbo](https://www.mariowiki.com/Mini-Turbo)). While held, an internal **boost counter** accumulates deterministically:
- In *Super Mario Kart* (1992), holding `B` + `L`/`R` + `Left`/`Right` increments the counter by `1` unit/frame for the first `20` frames and `2` units/frame thereafter; reaching **`128` units** (`74` frames ≈ `1.23` s at 60 Hz NTSC) arms a Mini-Turbo released upon interrupting the hold, granting a modest `2–3` km/h boost above normal `120–135` km/h top speed—crucially capable of skipping briefly across off-road penalties like a Mushroom ([Super Mario Wiki, Mini-Turbo](https://www.mariowiki.com/Mini-Turbo)).
- Later series iterations experimented with manual stick-waggle charging (*Mario Kart 64*, *Double Dash!!*, *DS*—spawning straightaway "snaking" exploits) before returning to deterministic angle-weighted boost counters in *Mario Kart Wii* (`5` units/frame when inward stick `≥ 0.5`, else `2`; blue sparks at `148`, Mini-Turbo at `270`, orange sparks at `448`, Super Mini-Turbo at `570`) and *Mario Kart 8* (`135 / 270 / 570`), then adding stat-scaled Ultra Mini-Turbos in *Mario Kart 8 Deluxe* (`0.621` s / `1.674` s / `2.633` s tutorial benchmark durations) ([Super Mario Wiki, Mini-Turbo](https://www.mariowiki.com/Mini-Turbo)).

Notice the risk-reward contrast between paradigms:

| Engineering Dimension | Hop-Drift State Machine (*Super Mario Kart* Lineage) | Continuous Slip-Angle Model (*art of rally*, *Circuit Superstars*, *Super Skidmarks*) |
| :--- | :--- | :--- |
| **Initiation Trigger** | Explicit hop/drift button modal lock (`L`/`R`) | Emergent from speed, steering angle, load transfer, or handbrake |
| **Angle Control** | Locked corner polarity; stick bends fixed curved arc | Free 360° yaw; throttle & counter-steer balance equilibrium angle |
| **Speed Tradeoff** | Drift *gains* net speed via Mini-Turbo exit payout | Over-sliding *scrubs* speed; optimal slip angle maximizes corner speed |
| **Feedback Grammar** | Discrete colored spark tiers & exhaust pop | Progressive skidmarks, tire smoke, dust plumes, RPM pitch, drift score |
| **Exploit / Failure Mode** | Straightaway snaking, firehopping, counter-charge bugs | Spin-outs on digital input, tank-slappers, low-speed oscillation |
| **Player Skill Expression** | Early commitment, boost-tier timing, apex clipping | Weight transfer, Scandinavian flicks, feathering throttle & tire wear |

*Absolute Drift* bridges both worlds aesthetically while staying physically continuous: its minimalist white-and-turquoise tarmac arenas convert sustained continuous slip angles and clipping-zone proximity into a real-time combo multiplier (`+8,840 X5`, see Visual Evidence below), proving that continuous drift physics pair naturally with arcade score-attack clarity ([Absolute Drift Steam Page, 2015](https://store.steampowered.com/app/320140/)). Meanwhile, *Circuit Superstars* grounds continuous tactile grip in motorsport attrition—layering tire degradation, fuel consumption, and damage pit-stop strategy directly over tire-to-asphalt bite ([Original Fire Games Interview, 2019](https://www.square-enix-games.com/en_GB/news/interview-original-fire-games-circuit-superstars); [Circuit Superstars Steam Page, 2023](https://store.steampowered.com/app/1097130/)).

---

## 4. Fake-Z / 2.5D Elevation, Suspension Springs, Ramp Ballistics & Articulated Trailer Physics

Purely flat `(x, y)` planes exhaust visual drama quickly. Classics such as *Ivan "Ironman" Stewart's Super Off Road* (1989), *Super Skidmarks* (1995), and *Ignition* (1996/1997) delivered exhilarating tabletop verticality—stadium dirt jumps, banked crossover hairpins, downhill speed plunges—without paying the cost or camera headaches of unconstrained 3D rigid-body physics ([Wikipedia, Super Off Road](https://en.wikipedia.org/wiki/Super_Off_Road); [Wikipedia, Super Skidmarks](https://en.wikipedia.org/wiki/Super_Skidmarks); [Wikipedia, Ignition](https://en.wikipedia.org/wiki/Ignition_(video_game))).

### 4.1 Decoupled "Fake-Z" Ballistics & Shadow Separation

In a **2.5D fake-Z architecture**, planar position `(x, y)`, heading `ψ`, and lateral physics remain 2D rigid-body state, augmented by a scalar vertical height `z` above the track heightfield `h(x, y)` and vertical velocity `v_z`. When a grounded car traverses a ramp whose surface slope gradient along its velocity heading yields vertical rise `s = ∇h · u_vel > 0`:

$$
\begin{aligned}
v_{z,\text{launch}} &= \max\!\left(v_z,\; v_{\text{planar}} \cdot \frac{dh}{ds}\right) \\
v_z &\leftarrow v_z - k_g\,g\,\Delta t, \qquad z \leftarrow z + v_z\,\Delta t
\end{aligned}
$$

Two critical design details separate snappy arcade jumps from sluggish, unplayable floatiness:
1. **Elevated gravity scale (`k_g ∈ [1.8, 2.8]`)**: Real Earth gravity (`9.81` m/s²) keeps high-speed cars airborne too long across compressed arcade tracks, blinding players to the next corner and starving steering agency. Multiplying gravity by `~2.2×` snaps vehicles back onto the dirt sharply while preserving a dramatic apex arc.
2. **Airborne physics gating**: While `z > h(x, y) + ε_ground`, tire traction, rolling drag, brake forces, and lateral impulse cancellation must drop to zero (or a small air-control blend of `0.05–0.15` for forgiving midair nose correction). Only aerodynamic drag persists. Simultaneously, heightfield collisions switch to pass-through on bridges/crossovers (*Super Skidmarks* famously used track cross-sections where vehicles risked mid-race T-bone collisions if separated by lap pace! ([Wikipedia, Super Skidmarks](https://en.wikipedia.org/wiki/Super_Skidmarks))), requiring a discrete **elevation layer ID** or `|z_A - z_B|` height-overlap filter before running 2D collision detection.

Visually, overhead orthographic/isometric projection compresses vertical rise completely unless paired with **detached ground shadows**: projecting the car sprite upward by `(0, -z * proj_scale)` (plus subtle perspective scale `1 + 0.015 * z`) while pinning its darkened shadow at `h(x, y)` (offset by sun azimuth and subtly softened/shrunk with altitude) gives players instant landing-timing intuition.

### 4.2 Raycast Suspension Springs & Roll/Pitch Visual Proxies

Modern 2.5D and tilted-3D top-down racers (*Circuit Superstars*, *art of rally*, *Space Dust Racing*) replace scalar fake-Z with **raycast suspension**—firing four downward rays from corner hardpoints rather than rotating physical sphere/cylinder wheel colliders ([Space Dust Studios, 2014](https://www.youtube.com/watch?v=LG1CtlFRmpU); [Young, 2019](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)). Each wheel computes its spring compression `x_s = L_rest - L_hit` and vertical compression velocity `v_s`, generating a Hooke's-law spring-damper force along the ground normal:

$$
F_{\text{susp}} = \max\!\left(0,\; k_s\,x_s - c_d\,v_s\right), \qquad c_{\text{crit}} = 2\sqrt{k_s\,m_{\text{corner}}}
$$

Clamping `F_susp ≥ 0` prevents springs from "sucking" the chassis back down onto a crest like glue when extending past `L_rest`. Setting damping ratio `ζ = c_d / c_crit` between `0.60` and `0.85` (slightly underdamped) gives satisfying visible rebound after landings without endless pogo oscillation. Using explicit Euler here is lethal: as noted in numerical integration benchmarks, stepping a spring of stiffness `k = 20` on unit mass at `dt = 0.03` s multiplies energy by `1 + k*dt^2 = 1.018` per frame—exploding to **`5.95×` initial energy in just `100` frames (`3` s)**—whereas semi-implicit Euler keeps orbits bounded provided `dt < 2 / sqrt(k)` ([Mighty Professional Tutorials, n.d.](https://mightyprofessionalgaming.com/tutorials/physics-from-scratch.html)).

Even with stable springs, high lateral grip on tall stylized cars (like trophy trucks or buses) generates enormous overturning torque `r_vertical × F_lat`, flipping vehicles uncontrollably onto their roofs. Hamish Young documents *Just Cause 4*'s pragmatic fix: decompose every tire impulse at the contact patch into linear and angular components, then **scale down the roll and pitch angular terms** (`0.25–0.55`) while keeping yaw torque intact ([Young, 2019](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)). Lightweight 2D engines achieve the exact same visual charm by computing chassis tilt angles purely as a second-order damped spring driven by filtered `(a_x, a_y)` acceleration—completely immune to rollover soft-locks!

### 4.3 Articulated Trailer & Caravan Physics (Jackknife Engineering)

Few top-down mechanics provoke more couch-party laughter than *Super Skidmarks*' (1995) attachable **caravan towing** mode, where Acid Software's Chris Blackbourn bolted a heavy swaying trailer behind the player's car—transforming clean drifts into whip-cracking weapons that knock rivals off course while dramatically destabilizing corner exits ([Wikipedia, Super Skidmarks](https://en.wikipedia.org/wiki/Super_Skidmarks)).

Implementing an articulated car-plus-trailer in 2D requires coupling two rigid bodies (tractor and trailer) via a revolute hitch joint offset `L_1` behind the tractor's rear axle and tongue length `L_2` ahead of the trailer axle. Leng Zhe and Mark A. Minor (2022) generalize the exact kinematic hitch-angle rate `ψ_h_dot` in the presence of rear-axle sideslip `β_R` and trailer sideslip `β_T` ([Zhe & Minor, 2022](https://arxiv.org/html/2207.07198v1)):

$$
\dot{\psi}_h = -v\left(\kappa + \frac{\sin(\psi_h - \beta_R + \beta_T)}{L_2\cos\beta_T} + \frac{L_1\,\kappa\cos(\psi_h + \beta_T)}{L_2\cos\beta_T}\right)
$$

Here `κ` is tractor instantaneous path curvature. Their theorem divides all tractor-trailer geometries into three stability classes based on hitch-to-tongue ratio: **Short**, **Medium** (arising only when `β_R ≠ 0`), and **Long** trailers (`L_2 > |L_1 sec β_T|`). In forward racing (`v > 0`), hitch angles self-stabilize toward zero provided trailer lateral grip stays balanced. However, under heavy drifting, collisions, or reversing (`v < 0`), crossing the **critical hitch angle** forces the system into a **jackknife state** where `sgn(ψ_h_dot)` stays locked regardless of maximum steering lock—folding the caravan straight into the tow car's rear fender! ([Zhe & Minor, 2022](https://arxiv.org/html/2207.07198v1)).

To make caravans thrilling yet raceable rather than rage-inducing physics traps:
- Place the hitch **on or very close to the rear axle** (`L_1 ≈ 0`–`0.25 * L_2`, pushing geometry firmly into the Long Trailer regime).
- Use a **revolute joint with hard angle limits** (`±75°` to `±95°`) plus a soft angular spring-damper restoring torque activated past `±60°` so side-swipes rebound like a whip instead of locking nose-to-bumper.
- Increase Box2D solver **substeps** (`4–8` substeps per `1/60` s frame) so high-speed whip tension never visibly stretches the towbar gap ([Box2D 3.2.0 Docs](https://box2d.org/documentation/md_simulation.html)).

---

## 5. Rotational Inertia, Angular Damping, Wall-Collision Restitution & Car-to-Car Shunting

Poor collision response destroys more arcade racers than imperfect tire curves. Players will forgive simplified traction models, yet they immediately quit if scraping an apex wall glues their nose to concrete, ricochets them across three hairpin barriers, or spins them 540° backward after a minor fender rub.

### 5.1 Rotational Inertia Scaling & Padé Angular Damping

For a rectangular chassis of length `l`, width `w`, and mass `m`, the exact planar moment of inertia about the vertical axis is `I_rect = m * (l^2 + w^2) / 12`. Real cars pack heavy engine/axle mass closer to the center, lowering inertia—*yet in games*, raising effective yaw inertia to **`1.3×–2.0× I_rect`** markedly improves cornering poise and prevents minor grazing hits from whipping the tail out violently.

Between steering inputs, angular velocity decays via engine angular damping `c_ang`. Box2D 3.2.0 explicitly documents its solver's Padé approximation of the continuous exponential decay `ω(t) = ω_0 * e^(-c*t)` across fixed step `h` ([Box2D 3.2.0 Docs](https://box2d.org/documentation/md_simulation.html)):

$$
\omega(t + h) \approx \frac{1}{1 + c_{\text{ang}}\,h}\,\omega(t)
$$

Notice Box2D's warning: while `c_ang` is nearly timestep-independent for tiny values (`< 1.0`), racing games routinely apply heavier angular damping (`2.0–6.0`) to kill unwanted spin energy—making **fixed timestep mandatory**, because doubling `h` alters the effective decay curve dramatically ([Box2D 3.2.0 Docs](https://box2d.org/documentation/md_simulation.html)). *iforce2d* recommends applying explicit tire-yaw impulse damping (`0.1 * I * -ω` per tire step) rather than solely relying on world `angularDamping`, because world damping resists intentional steering turns equally with unintentional collision spins ([iforce2d, 2014](https://www.iforce2d.net/b2dtut/top-down-car)).

### 5.2 Solving the Three Classic Collision Pathologies

**1. Wall-Sticking & Ghost Collisions.** Two distinct bugs glue cars onto track boundaries. First, pressing full throttle into a barrier drives a frictional Coulomb impulse tangential to the wall normal (`F_t ≤ μ_wall * F_n`); if `μ_wall ≥ 0.4`, scrubbing the outer guardrail violently brakes the car to a crawl or snags it perpendicular to the wall. Setting **barrier surface friction extremely low (`μ_wall = 0.04–0.12`)** turns guardrails into forgiving "butter walls" that bleed a predictable speed penalty while sliding the nose forward. Second, even with `μ_wall = 0`, segmented tile or polygon walls trigger **ghost collisions**: as Erin Catto demonstrates in his Box2D architecture analysis, a sliding car slightly overlapping `edge_1` hits the exposed internal seam of `edge_2`, generating a perpendicular normal opposing forward motion like tripping over a sidewalk crack ([Catto, 2020](https://box2d.org/posts/2020/06/ghost-collisions/)). Box2D mitigates this via `b2ChainShape` storing adjacent **ghost vertices** that clip contact normals to the valid Voronoi wedge—and Catto proves that fully robust ghost elimination requires **one-sided edge chains** (winding normals strictly inward toward the asphalt), since evaluating two-sided concave corners accurately would require an expensive global point-in-polygon solve ([Catto, 2020](https://box2d.org/posts/2020/06/ghost-collisions/)). Rounding the vehicle's collision hull—using a `CapsuleShape2D` ([KidsCanCode, n.d.](https://kidscancode.org/godot_recipes/4.x/2d/car_steering/)) or chamfered 8-vertex octagon ([iforce2d, 2014](https://www.iforce2d.net/b2dtut/top-down-car))—further eliminates sharp front-bumper corners catching on wall bevels.

**2. Pinball Bounce-Loops & Baumgarte Energy Injection.** Naive high restitution (`e_wall = 0.6–0.9`) transforms tight chicanes into pachinko machines where one lateral error bounces a car sideways from wall A to wall B across multiple frames. Worse, **naive Baumgarte stabilization** injects phantom bounce energy even when `e = 0`! In sequential-impulse solvers (Catto GDC 2006 / 2009), feeding overlap error `β * depth` directly into the velocity constraint `j = -(1 + e) * v_n + β * depth` converts static overlap into real post-separation kinetic energy ([Catto, 2009](https://box2d.org/files/ErinCatto_ModelingAndSolvingConstraints_GDC2009.pdf); [Onarheim, 2021](https://erikonarheim.com/posts/understanding-collision-constraint-solvers/)). Three fixes eliminate pinball loops:
- Separate **positional depenetration** ("pseudo-impulse" / split-impulse correction in Box2D and Jolt) from velocity solving, applying a `slop` tolerance (e.g., `0.01–0.02` m) and conservative steering constant (`~0.2`) so overlapping cars push smoothly apart without gaining velocity ([Onarheim, 2021](https://erikonarheim.com/posts/understanding-collision-constraint-solvers/); [Mighty Professional Tutorials, n.d.](https://mightyprofessionalgaming.com/tutorials/physics-from-scratch.html)).
- Set a **restitution velocity threshold** (`restitutionThreshold`, e.g., `1.0–2.5` m/s in Box2D) so slow scraping contacts solve as strictly inelastic (`e = 0`) without micro-jitter ([Box2D 3.2.0 Docs](https://box2d.org/documentation/md_simulation.html)).
- **Override Box2D's default restitution mixing!** By default, Box2D uses `max(e_A, e_B)` for restitution and `sqrt(μ_A * μ_B)` for friction ([Box2D 3.2.0 Docs](https://box2d.org/documentation/md_simulation.html)). That means giving cars `e_car = 0.40` for lively bumper shunting *automatically* makes them bounce at `0.40` off a dead `e_wall = 0.05` guardrail! Registering a custom `b2RestitutionCallbackFcn` (or material-pair table) lets **car-vs-car** impacts use `0.25–0.45` while **car-vs-wall** impacts stay dead at `0.05–0.15`.

**3. Spin-Lock & Infinite Torque Spirals.** When a wall or rival clips the far corner of a car bumper (`r` large), the collision impulse generates torque `τ_col = r × J`, often imparting `8–15` rad/s of instantaneous spin. Under heavy contact stacks or sticky corner wedges, the vehicle enters **spin-lock**—gyrating backward out of player steering authority. Production arcade racers combine three guardrails: (a) **virtual lever-arm shortening** on contact response (evaluating impulse torque with `r_eff = 0.25–0.50 * r`, eliminating realistic PIT-maneuver spinouts in party racers); (b) **post-collision angular velocity clamping** (`|ω| ≤ ω_cap`, e.g., `3.5–5.5` rad/s); and (c) **recovery damping torque** that triples angular damping whenever `|ω|` exceeds player-commanded yaw rate or when the player actively steers opposite the spin.

### 5.3 Car-to-Car Shunting, Mass Ratios & Continuous Collision Detection

Door-to-door rubbing defines isometric pack racing (*Circuit Superstars*, *Super Skidmarks*). As *iforce2d* emphasizes, mass ratios govern collision readability: if a heavy truck (`mass = 3.0`) sideswipes a micro-car (`mass = 0.8`), pure Newtonian impulses hurl the light car catastrophically sideways ([iforce2d, 2014](https://www.iforce2d.net/b2dtut/top-down-car)). Most arcade racers compress effective mass ratios tightly (`1.0:1.0` to `1.0:1.4`) inside car-to-car contact callbacks, reserving heavy mass separation purely for dedicated battering classes (like buses in *Ignition* or Eurotrucks in *Circuit Superstars*). Finally, at nitro speeds (`> 50` m/s relative to `0.5` m thin inner hairpin barriers), discrete collision checks at `60` Hz advance `> 0.83` m per tick—tunneling straight through walls. Enabling **Continuous Collision Detection (CCD)**—swept Time-of-Impact checks enabled by default against static geometry in Box2D, and selectively via `isBullet` between high-speed dynamic actors—plus `4` solver substeps prevents tunneling artifacts entirely ([Box2D 3.2.0 Docs](https://box2d.org/documentation/md_simulation.html)).

---

## 6. Surface Friction Matrix & Archetype Tuning Parameter Table

To ground tuning decisions quantitatively while maintaining strict transparency between empirical citations and engineering heuristics, the two tables below explicitly separate **normalized illustrative tuning ranges** (derived as dimensionless multipliers relative to baseline Dry Asphalt = `1.00`) from Edy's published Magic Formula reference peaks ([Edy's Projects, 2011](https://www.edy.es/dev/docs/pacejka-94-parameters-explained-a-comprehensive-guide/)). Developers should treat these values as starting vertical-slice budgets rather than universal constants—every engine's world-scale unit, chassis mass, and camera FOV shifts absolute impulse magnitudes.

### 6.1 Multi-Surface Physics Matrix (Normalized to Dry Asphalt = `1.00`)

| Surface Type | Lateral Grip (`μ_lat`) | Longitudinal Grip (`μ_long`) | Rolling Drag Mult. | Drift Retention (`k_drift` @ 60 Hz) | Simplified Pacejka `D` Ref.\* | Suspension Bump Noise | Visual / Audio Feedback Hook |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Dry Asphalt** | `1.00` | `1.00` | `1.00` | `0.85–0.90` | `1.00` | `0.00` | Dark rubber skid ribbon, high-pitch tire squeal |
| **Wet Asphalt** | `0.72–0.82` | `0.76–0.85` | `1.10` | `0.91–0.94` | `0.82` | `0.02` | Translucent sheen, water spray plume, muted hiss |
| **Rumble Curbs** | `0.85–0.95` | `0.90–0.95` | `1.05–1.15` | `0.88–0.91` | N/A | `0.35–0.60` | Chassis Z-jitter, controller rumble, sawtooth thrum |
| **Packed Dirt / Gravel** | `0.62–0.74` | `0.68–0.80` | `1.25–1.45` | `0.93–0.955` | N/A | `0.15–0.30` | Persistent ruts, brown dust billows, gravel scatter |
| **Off-Road Grass / Sand** | `0.48–0.65` | `0.55–0.70` | `1.80–3.20` | `0.92–0.95` | N/A | `0.25–0.45` | Green/ochre clods, speed-drop vignette, mud bass |
| **Packed Snow** | `0.35–0.50` | `0.40–0.55` | `1.40–1.80` | `0.955–0.97` | `0.30` | `0.10–0.20` | Carved white tire trenches, soft crunch foley |
| **Sheet Ice** | `0.12–0.24` | `0.18–0.30` | `0.80–1.00` | `0.98–0.992` | `0.10` | `0.00` | Specular glint marks, zero squeal, wind whistle |
| **Oil Slick (Hazard)** | `0.08–0.15` | `0.15–0.25` | `0.95` | `0.985–0.995` | N/A | `0.00` | Rainbow decal, forced angular spin impulse override |

*\*Empirical Pacejka `D` reference column reproduces longitudinal peak values reported in [Edy's Projects (2011)](https://www.edy.es/dev/docs/pacejka-94-parameters-explained-a-comprehensive-guide/); all other columns are illustrative normalized engineering ranges calibrated for top-down game-feel tuning.*

### 6.2 Handling Archetype Tuning Blueprint (Illustrative Engineering Ranges)

| Tuning Parameter | Pure Arcade / Kart (*SMK* lineage) | Party Shunt / Combat (*Super Skidmarks*, *Ignition*) | Drift Score-Attack (*Absolute Drift*) | Simcade Motorsport (*Circuit Superstars*) | Top-Down Rally Sim (*art of rally*) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Core Physics Model** | Kinematic + Hop-Drift FSM | 2D Rigid Body + Fake-Z + Joint | 2D Dynamic Bicycle + Drift Boost | 2D/3D Raycast + Tire Wear | Custom 4-Wheel + Load Transfer |
| **Fixed Tick / Substeps** | `60 Hz / 1` | `60 Hz / 4` (for trailers) | `60–120 Hz / 2` | `60–120 Hz / 2–4` | `100–120 Hz / 2–4` |
| **Rear-to-Front Grip Bias** | Modal (locked arc) | `0.88–0.95` (tail-happy) | `0.78–0.88` (oversteer) | `0.95–1.04` (neutral-tight) | `0.86–0.98` (surface-tuned) |
| **Drift Factor (`k_drift`)** | N/A (state curve) | `0.92–0.95` | `0.945–0.97` | `0.88–0.93` | `0.91–0.96` |
| **Counter-Steer Assist (`k_cs`)** | Auto-held arc | `0.30–0.45` | `0.35–0.55` | `0.10–0.25` (optional) | `0.00–0.20` (scalable slider) |
| **Angular Damping (`c_ang`)** | `6.0+` (instant lock) | `3.0–4.5` | `2.2–3.5` | `2.8–4.0` | `1.8–3.0` |
| **Wall Restitution (`e_wall`)** | `0.05–0.10` | `0.15–0.28` | `0.05–0.10` | `0.05–0.12` | `0.02–0.08` |
| **Car-to-Car Restitution (`e_car`)** | `0.30–0.45` | `0.35–0.55` | N/A (solo / ghost) | `0.18–0.28` | N/A (stage rally) |
| **Off-Road Drag Mult.** | `2.5–4.0` (boost skips) | `1.4–2.0` | `1.0–1.5` (walled) | `2.0–3.2` (strict) | `1.8–2.8` (ditch penalty) |
| **Ramp Gravity Mult. (`k_g`)** | `2.0–2.6` | `1.8–2.4` | N/A (flat arenas) | `1.5–2.0` | `1.3–1.8` |
| **Bump Lever-Arm Scale** | `0.10–0.25` | `0.35–0.55` | `0.20–0.35` | `0.50–0.75` | `0.70–1.00` |

Notice the commercial lesson embedded across columns: moving rightward increases **mechanical expressiveness and skill ceiling**, yet also elevates controller-tuning friction and player onboarding risk—precisely why *art of rally* shipped adjustable steering/assist presets and *Circuit Superstars* faced vocal feedback whenever gamepad sensitivity felt binary ([Circuit Superstars Steam Page, 2023](https://store.steampowered.com/app/1097130/)).

---

## 7. Fixed-Timestep 2D/2.5D Vehicle Physics Pipeline

Variable-delta-time loops (`dt = frameTime`) poison vehicle physics deterministically: a stutter from `16.6` ms to `50` ms triples lateral impulse steps, breaks Padé damping invariance, alters jump heights on ramps, and triggers explicit-Euler spring explosions ([Fiedler, 2004](https://gafferongames.com/post/fix_your_timestep/); [Box2D 3.2.0 Docs](https://box2d.org/documentation/md_simulation.html)). Glenn Fiedler's canonical **fixed-timestep accumulator** decouples render refresh rate from simulation ticks:

1. Clamp incoming `frameTime` (e.g., `<= 0.25` s) to avoid the **spiral of death** when simulation cost temporarily exceeds wall-clock frame budget ([Fiedler, 2004](https://gafferongames.com/post/fix_your_timestep/)).
2. Add `frameTime` to `accumulator` (or an integer nanosecond counter, avoiding floating-point cancellation drift noted in modern refinements by [Tomsu, 2024](https://jakubtomsu.github.io/posts/input_in_fixed_timestep/)).
3. Consume discrete `dt` steps (`1/60` s, optionally running `4` inner substeps = `240` Hz for joints/suspension) while latching discrete button edges (hop, handbrake toggle, nitro) so presses never drop on zero-tick frames or double-fire on two-tick frames ([Tomsu, 2024](https://jakubtomsu.github.io/posts/input_in_fixed_timestep/)).
4. Compute render blend factor `alpha = accumulator / dt` and linearly interpolate positions (`slerp` or shortest-arc angle lerp for headings/pitch/roll) between `previousState` and `currentState`, eliminating beat-frequency micro-stutter on `144` Hz monitors running a `60` Hz physics core ([Fiedler, 2004](https://gafferongames.com/post/fix_your_timestep/)).

The flowchart below illustrates the complete execution order inside a production 2D/2.5D fixed-timestep vehicle physics step, uniting surface queries, load transfer, anisotropic tire clamps, semi-implicit Euler integration, ghost-free chain-shape contact solving, and render-side VFX interpolation:

```mermaid
flowchart TD
    A["Display Frame Loop: Measure frameTime"] --> B["Clamp frameTime <= 0.25s (Anti-Spiral of Death)"]
    B --> C["Add frameTime to Integer/Double Accumulator"]
    C --> D{"accumulator >= fixed dt?"}
    D -- "No" --> N["Compute alpha = accumulator / dt"]
    N --> O["Interpolate prev & curr State (Pos, Yaw, Fake-Z)"]
    O --> P["Render Car, Detached Shadow, Skidmarks & Particles"]
    D -- "Yes" --> E["Latch Buffered Inputs (Steer, Throttle, Brake, Hop/Handbrake)"]
    E --> F["Save previousState; Begin Substep Loop (1..N, e.g. N=4)"]
    F --> G["Sample Surface Material, Slope Gradient & Layer ID"]
    G --> H["Update Fake-Z / Raycast Suspension & Virtual Load (Wf, Wr, dWlat)"]
    H --> I{"Grounded (z <= h + eps)?"}
    I -- "No (Airborne)" --> J["Zero Tire Grip; Apply Aero Drag & Gravity (k_g * g)"]
    I -- "Yes (Grounded)" --> K["Decompose v_fwd/v_lat; Apply Slip Curve + Friction Circle + Lat Clamp"]
    K --> L["Apply Counter-Steer Assist, Engine Force & Drift Decay"]
    J --> M["Semi-Implicit Euler Step (v += a*dt, p += v*dt) & Pade Damping"]
    L --> M
    M --> Q["Broadphase + SAT/CCD + One-Sided Chain Shape (Ghost-Free Walls)"]
    Q --> R["Sequential Impulses: Custom e_wall/e_car Callback, Spin Cap & Trailer Joints"]
    R --> S["Post-Step Split Depenetration (Slop) & Substep Check"]
    S --> T["Decrement accumulator -= dt"]
    T --> D
```

Notice the strict ordering constraint between stages `K → M → Q → R`: tire impulses and suspension springs run *before* velocity integration (`M`), while contact constraints (`Q → R`) resolve *after* proposed velocity advances and *before* positional depenetration (`S`). Running tire clamping *after* wall resolution would overwrite barrier bounce velocity on the very frame of impact, resurrecting wall-sticking. Equally vital for online rollback or ghost replays (covered in Chapter 10): keeping stage `G–S` strictly deterministic—no render-thread reads, fixed floating-point step, integer accumulator—ensures bit-repeatable physics runs across `60` Hz Steam Decks, `120` Hz phones, and `240` Hz esports monitors.

---

## Visual Evidence

The three verified gameplay captures below ground the chapter's mathematical models in concrete visual telemetry across three distinct top-down/isometric eras and handling archetypes.

![Absolute Drift minimalist arena drift angle and four-track skidmarks](../screenshots/absolute_drift_02.jpg)
*Figure 4.1 — Continuous Slip-Angle Geometry & Diegetic Drift Scoring in **Absolute Drift** ([Steam Store, App 320140](https://store.steampowered.com/app/320140/)). In this 1920×1080 capture of a bright off-white waterfront arena framed by turquoise water, red-and-white bollards, and bottom-edge tire stacks, the yellow-and-black car holds a sustained lateral slip angle sweeping along the right barrier. Three to four distinct dark curving tire ribbons trail out behind the chassis into a soft white smoke bloom, visually separating front and rear wheel paths under yaw divergence. Top-left telemetry (`SCORE 0`, `+8,840 X5`, `LAP 1 | 3`) and the world-space red `+2400` popup translate continuous angular slip directly into arcade risk-reward scoring.*

![Circuit Superstars dirt hairpin shunting sparks and airborne detached shadows](../screenshots/circuit_superstars_02.jpg)
*Figure 4.2 — Pack Collision Shunting, 2.5D Shadow Separation & Tire-Wear Telemetry in **Circuit Superstars** ([Steam Store, App 1097130](https://store.steampowered.com/app/1097130/)). This 1920×1080 elevated isometric capture of a packed-dirt rallycross hairpin (`8/12 Pos`, `1/3 LAP`) simultaneously illustrates three engineering systems analyzed in this chapter: (1) low-restitution car-to-car shunting in the hairpin center, where light-blue, yellow, and white/blue (`#7`) trucks make contact accompanied by crisp white radial impact sparks without spinning into deadlock; (2) trailing dirt dust plumes revealing lateral tire slip through the bend; and (3) on the right straightaway, a five-truck pack (`#91`, `#9`, `#3`, `#4`, `#12`) launched airborne over a bump crest with clearly **detached ground shadows** underneath their tires confirming vertical ballistic state. Lower-left radial gauges track car health (`100`), fuel (`98`), and tire degradation (`99`).*

![Super Skidmarks Amiga coastal hairpin persistent tire marks and sideways contact](../screenshots/super_skidmarks_yt_2ZXpvhXPpd4.jpg)
*Figure 4.3 — Persistent Surface Wear & High-Angle Collision Contact in **Super Skidmarks** (1995 Amiga capture, YouTube provenance [`2ZXpvhXPpd4`](https://www.youtube.com/watch?v=2ZXpvhXPpd4)). Note provenance: this image is a 4:3 YouTube gameplay video thumbnail (`sddefault.jpg`) displayed with vertical pillarbox margins rather than a native high-resolution remaster frame. Across the banked coastal asphalt hairpin bordered by red-and-white curbs, stone perimeter blocks, and palm trees, cumulative tire tracks and pockmarks visibly darken the ideal mid-corner line—a pioneering 16-bit feedback loop linking slip velocity to persistent visual state. Entering the bend, the blue buggy strikes the beige striped buggy sharply sideways at a near-perpendicular yaw angle while the red (`3RD`) and teal (`4TH`) buggies sweep cleanly around the lower curb, showcasing the era's signature "crash-bang-wallop" low-wall-sticking arcade tuning.*

---

## References

1. Monster, Marco (2003). *Car Physics for Games* (v1.9, archived mirror by Adam Sawicki). [https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html](https://www.asawicki.info/Mirror/Car%20Physics%20for%20Games/Car%20Physics%20for%20Games.html)
2. Spacejack (n.d.). *carphysics2d: Simple 2D car physics (JavaScript port of Marco Monster)*. GitHub. [https://github.com/spacejack/carphysics2d](https://github.com/spacejack/carphysics2d)
3. iforce2d (2014). *Box2D C++ tutorials — Top-down car physics*. [https://www.iforce2d.net/b2dtut/top-down-car](https://www.iforce2d.net/b2dtut/top-down-car)
4. KidsCanCode (n.d.). *Car steering — Godot 4 Recipes*. [https://kidscancode.org/godot_recipes/4.x/2d/car_steering/](https://kidscancode.org/godot_recipes/4.x/2d/car_steering/)
5. Engineering .NET (2010). *Simple 2D car steering physics in games*. [http://engineeringdotnet.blogspot.com/2010/04/simple-2d-car-physics-in-games.html](http://engineeringdotnet.blogspot.com/2010/04/simple-2d-car-physics-in-games.html)
6. Fiedler, Glenn (2004). *Fix Your Timestep!*. Gaffer On Games. [https://gafferongames.com/post/fix_your_timestep/](https://gafferongames.com/post/fix_your_timestep/)
7. Tomsu, Jakub (2024). *Reliable fixed timestep & inputs*. [https://jakubtomsu.github.io/posts/input_in_fixed_timestep/](https://jakubtomsu.github.io/posts/input_in_fixed_timestep/)
8. Kong, Jason, Mark Pfeiffer, Georg Schildbach, & Francesco Borrelli (2015). *Kinematic and Dynamic Vehicle Models for Autonomous Driving Control Design*. IEEE Intelligent Vehicles Symposium (IV). [https://nuhuo08.github.io/control/IV_KinematicMPC_jason.pdf](https://nuhuo08.github.io/control/IV_KinematicMPC_jason.pdf)
9. Edy's Projects (2011). *Pacejka '94 parameters explained – a comprehensive guide*. [https://www.edy.es/dev/docs/pacejka-94-parameters-explained-a-comprehensive-guide/](https://www.edy.es/dev/docs/pacejka-94-parameters-explained-a-comprehensive-guide/)
10. Wikipedia (n.d.). *Hans B. Pacejka* (Magic Formula tire models). [https://en.wikipedia.org/wiki/Hans_B._Pacejka](https://en.wikipedia.org/wiki/Hans_B._Pacejka)
11. MathWorks (n.d.). *Tire defined by Magic Formula coefficients — MATLAB & Simulink Documentation*. [https://www.mathworks.com/help/sdl/ref/tiremagicformula.html](https://www.mathworks.com/help/sdl/ref/tiremagicformula.html)
12. Young, Hamish (2019). *Vehicle Physics and Tire Dynamics in Just Cause 4* (Avalanche Studios). GDC 2019 Presentation Slides. [https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf](https://media.gdcvault.com/gdc2019/presentations/Young_Hamish_Vehicle_Physics_And.pdf)
13. Harris, Matthew (2018). *Vehicle Feel Masterclass: Balancing Arcade Accessibility with Simulation Depth* (Criterion Games). GDC Vault. [https://www.gdcvault.com/play/1025295/Vehicle-Feel-Masterclass-Balancing-Arcade](https://www.gdcvault.com/play/1025295/Vehicle-Feel-Masterclass-Balancing-Arcade)
14. Beckman, Brian (n.d.). *The Physics of Racing, Part 1: Weight Transfer*. Pelican Parts Technical Article Mirror. [https://www.pelicanparts.com/techarticles/physics_racing/part1.htm](https://www.pelicanparts.com/techarticles/physics_racing/part1.htm)
15. Wikipedia (n.d.). *Scandinavian flick*. [https://en.wikipedia.org/wiki/Scandinavian_flick](https://en.wikipedia.org/wiki/Scandinavian_flick)
16. Super Mario Wiki (n.d.). *Mini-Turbo* (citing TASVideos, Nintendo Official Guidebooks, and frame-count thresholds). [https://www.mariowiki.com/Mini-Turbo](https://www.mariowiki.com/Mini-Turbo)
17. Dooley, Kevin (2019). *Art of Rally gameplay and developer interview* (Dune Casu, Funselektor). Team VVV. [https://www.teamvvv.com/interviews/art-of-rally-gameplay-and-developer-interview/](https://www.teamvvv.com/interviews/art-of-rally-gameplay-and-developer-interview/)
18. PC Gamer (2019). *Art of Rally is a stylized racing game from the maker of Absolute Drift*. [https://www.pcgamer.com/art-of-rally-is-a-stylized-racing-game-from-the-maker-of-absolute-drift/](https://www.pcgamer.com/art-of-rally-is-a-stylized-racing-game-from-the-maker-of-absolute-drift/)
19. Funselektor Labs (n.d.). *About Funselektor*. [https://www.funselektor.com/about](https://www.funselektor.com/about)
20. Square Enix Blog (2019). *Original Fire Games on CIRCUIT SUPERSTARS*. [https://www.square-enix-games.com/en_GB/news/interview-original-fire-games-circuit-superstars](https://www.square-enix-games.com/en_GB/news/interview-original-fire-games-circuit-superstars)
21. Space Dust Studios (2014). *Space Dust Racing UE4 Arcade Vehicle Physics Tour*. YouTube. [https://www.youtube.com/watch?v=LG1CtlFRmpU](https://www.youtube.com/watch?v=LG1CtlFRmpU)
22. Zhe, Leng, & Mark A. Minor (2022). *The Effect of Sideslip on Jackknife Limits During Low Speed Trailer Operation*. arXiv:2207.07198v1. [https://arxiv.org/html/2207.07198v1](https://arxiv.org/html/2207.07198v1)
23. Wikipedia (n.d.). *Super Skidmarks*. [https://en.wikipedia.org/wiki/Super_Skidmarks](https://en.wikipedia.org/wiki/Super_Skidmarks)
24. Wikipedia (n.d.). *Super Off Road* (*Ivan 'Ironman' Stewart's Super Off Road*). [https://en.wikipedia.org/wiki/Super_Off_Road](https://en.wikipedia.org/wiki/Super_Off_Road)
25. Wikipedia (n.d.). *Ignition (video game)*. [https://en.wikipedia.org/wiki/Ignition_(video_game)](https://en.wikipedia.org/wiki/Ignition_(video_game))
26. Catto, Erin (2020). *Ghost Collisions*. Box2D. [https://box2d.org/posts/2020/06/ghost-collisions/](https://box2d.org/posts/2020/06/ghost-collisions/)
27. Catto, Erin (n.d.). *Box2D 3.2.0 Documentation — Simulation*. [https://box2d.org/documentation/md_simulation.html](https://box2d.org/documentation/md_simulation.html)
28. Catto, Erin (2009). *Modeling and Solving Constraints*. Game Developers Conference (GDC 2009). [https://box2d.org/files/ErinCatto_ModelingAndSolvingConstraints_GDC2009.pdf](https://box2d.org/files/ErinCatto_ModelingAndSolvingConstraints_GDC2009.pdf)
29. Onarheim, Erik (2021). *Understanding Collision Constraint Solvers*. [https://erikonarheim.com/posts/understanding-collision-constraint-solvers/](https://erikonarheim.com/posts/understanding-collision-constraint-solvers/)
30. Mighty Professional Tutorials (n.d.). *Physics Simulation — Build a Game Engine*. [https://mightyprofessionalgaming.com/tutorials/physics-from-scratch.html](https://mightyprofessionalgaming.com/tutorials/physics-from-scratch.html)
31. Steam Store (2015). *Absolute Drift* (App ID 320140 — screenshot provenance for `absolute_drift_02.jpg`). [https://store.steampowered.com/app/320140/](https://store.steampowered.com/app/320140/)
32. Steam Store (2023). *Circuit Superstars* (App ID 1097130 — screenshot provenance for `circuit_superstars_02.jpg` & community control reviews). [https://store.steampowered.com/app/1097130/](https://store.steampowered.com/app/1097130/)
33. YouTube (n.d.). *Super Skidmarks Amiga Gameplay* (Video ID `2ZXpvhXPpd4` — screenshot provenance for `super_skidmarks_yt_2ZXpvhXPpd4.jpg`). [https://www.youtube.com/watch?v=2ZXpvhXPpd4](https://www.youtube.com/watch?v=2ZXpvhXPpd4)

---

[← Topic Index](../README.md) | [← Previous](./21_new_star_gp.md) | [Next →](./23_camera_systems_screen_edge_and_track_readability.md)
