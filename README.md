# Connected Wind Tower (WindGUI_v1.py)
This is the code which will run on the central computer. To run this file make sure you have all the required dependencies installed (below), also make sure that **WindGUI_v1.py** is in the same directory as **particle.py**. Then navigate to the directory containing this file and run the command ‘python3 WindGUI_v1.py’.

**Note:** You must also change the username and password on LINE 22 of WindGUI_v1.py to your credentials for the Particle website/cloud.
## Python Version and Packages Used

Python Version: **Python 3.9.1**

Packages used:
- pytz (https://pypi.org/project/pytz/)
- python-dateutil (https://pypi.org/project/python-dateutil/)
- requests (https://pypi.org/project/requests/)
- pexpect (https://pypi.org/project/pexpect/)
- numpy (https://pypi.org/project/numpy/)

These packages can all be installed with pip provided you have Python installed and setup, for example 

`$ pip install pytz` 

or 

`$ python -m pip install pytz` 

for the pytz library.

# Turbine Code (PhotonMain.ino)
Each particle photon needs to be set up individually. This is done through the Particle Web IDE. The steps listed below can be used to flash the code to the particle photon.

- Set up the particle photon with the desired account. This can be done by following these instructions https://docs.particle.io/quickstart/photon/.
- Go to https://build.particle.io/build/new and create a new application.
- Put the code from the file PhotonMain.ino into the new application and save it
- At the bottom right of screen, click to select the desired device to flash the code to (you should see the name of your device)
- At the top left of the screen, flash the code (with the little lightning symbol) to the specified device

The particle photon should now be executing the file PhotonMain.ino whenever it is powered on. 

