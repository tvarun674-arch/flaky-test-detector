# Flaky test detector
Repeat pytest tests and visualize mixed outcomes. The demo intentionally alternates pass/fail; it is not evidence of production flakiness.

`pip install -r requirements.txt`

`python detect.py test_demo.py::test_simulated_flaky 10`

`streamlit run dashboard.py`
