from navigate import Navigation
from Checklout import Checkout
from DASHBOARD import Dashboard

DASH=Dashboard()
driver=DASH.View()
Out=Checkout(driver)
Out.Check()
