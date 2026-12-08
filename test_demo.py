import os
def test_stable(): assert 2+2==4
def test_simulated_flaky(): assert int(os.getenv('DEMO_RUN','0')) % 2 == 0
