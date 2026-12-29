"""The model year of the outer body. The 1999 US truck is the default. Set LC_YEAR=2006 to build the 2006 body of the first project.
A value here is a 1999 value only when a source gives it. The sources are in knowledge/1999-BODY.md."""
import os
Y99 = os.environ.get('LC_YEAR', '1999') != '2006'
# Wheel: 16x8JJ with P275/70R16 on a 1999, 18x8JJ with P275/60R18 on a 2006 (owner's manuals OM60850U and OM60B63U).
DR = 25.4 if Y99 else 0.          # the bead seat of a 16 inch rim is 25.4 mm nearer to the axle
# The well of the 16 inch rim is not as deep, so the rim clears the brake calipers (182 mm from the axle in this model). DW moves the well and DV the valve seat. Estimates.
DW = 11.5 if Y99 else 0.
DV = 15. if Y99 else 0.
RT = 395.7 if Y99 else 393.6      # tire radius without load: 16*25.4/2+275*.70, and 18*25.4/2+275*.60
