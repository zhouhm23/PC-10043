# Research record

2026-12-30. Checked Fluid dynamics PC-10043 and the contributions file. GitHub searches included PC-10043, PC-010043, "reduced planar vorticity" and the paper identifier. No overlapping PR or solution found. Read Drivas and Elgindi equation (123), Problem 7 and the accompanying remark.

The direct bound on the velocity gradient requires a radial derivative of the angular coefficient, so bounding the integrated coefficient alone would leave a gap. A preliminary estimate using the expanding coordinate required a quadrant sign. The coordinate product cancels the accumulated strain and removes that restriction. Reflection of the advected scalar in the second axis isolates the active part without requiring both symmetries in the data.

Rechecked velocity signs and differentiated the log-polar system. The initial SymPy matrix equality test compared expression trees and failed. Simplifying the difference gives the zero matrix. Ran python check.py (SymPy 1.13.1). The product equation, both polar velocities and the Jacobian passed. The estimate uses one fixed metric per trajectory and horizon to avoid differentiating a varying weight. The shrinking-disk argument uses angular averages on full circles within each disk.

This gives necessary conditions on the radial shear, with no construction of a growing solution. No claim of global smoothness or uniqueness outside the specified classical class.
