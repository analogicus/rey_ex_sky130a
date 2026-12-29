# REY_EX

A 1 to 4 NMOS current mirror. The input device is `xo1`, diode connected, and
the output is two instances of two devices each. 5 uA in IBPS_5U gives 20 uA in
IBNS_20U.

The layout stacks the five devices, with a tap cell below and above. `cicpy
sch2mag` places them from the schematic, with the diode connected twin
`REYATR_NCH_4C5F0D` for `xo1`, and routes them as the sidecar `REY_EX.py` says.
Change the sidecar, not the `.mag`: it is written again every time.
