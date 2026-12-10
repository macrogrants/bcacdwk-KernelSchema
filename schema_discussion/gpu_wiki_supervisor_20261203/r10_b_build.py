"""Rebuild the discussion-only views. Re-fetch optional fixed sweep inputs with r10_b_curves.py."""
import r10_b_h1
import r10_b_h2
import r10_b_h3
from r10_b_common import export

if __name__=='__main__':
    r10_b_h1.build()
    r10_b_h2.build()
    r10_b_h3.build()
    export()
