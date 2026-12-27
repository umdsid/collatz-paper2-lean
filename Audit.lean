import CollatzCritical

/-! Print the axioms used by the main declarations.  Expected: propext, Classical.choice, Quot.sound only.
Run: `lake env lean Audit.lean` -/

#print axioms CollatzCritical.Displacement.displacement_dvd
#print axioms CollatzCritical.Displacement.escape_divisor_bound
#print axioms CollatzCritical.GapIdentity.log_gap
#print axioms CollatzCritical.GapIdentity.escape_identity
#print axioms CollatzCritical.Tilt.two_rpow_one_add_thetaStar
#print axioms CollatzCritical.Tilt.rho_identity_concrete
#print axioms CollatzCritical.Tilt.geometric_pmf_sum
#print axioms CollatzCritical.Selection.not_seven_dvd_gap
#print axioms CollatzCritical.Divisor.expectation_log_divisor
#print axioms CollatzCritical.Survivors.U_nonneg
#print axioms CollatzCritical.Reduction.reaches_one_of_descent
