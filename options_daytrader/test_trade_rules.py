from trade_rules import *
def test_fee(): assert nbdb_option_fee(3)==6.25 and nbdb_option_fee(10)==9.50
def test_half(): assert half_size_contracts(816,0.62,1.446)==4  # budget 408 CAD
def test_limit(): assert limit_price(0.65,0.67)==0.67 and limit_price(0,1.46) is None
def test_filters(): assert move_already_happened(48) and earnings_block(1,True)
def test_iv(): assert iv_crush_dip(0.30,0.24,True,True)
