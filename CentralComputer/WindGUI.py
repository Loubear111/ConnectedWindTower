import particle
import json
import tkinter as tk

p = None
deviceID = None
donline = "offline"

# Try to login to the particle cloud service
try:
	p = particle.Particle("louisbarrett98@gmail.com", "Toast795")
except TypeError as e:
	print(e)
	print("**Error logging in, check your credentials**")
	exit()

# Function to call the cloud function toggleLED that is ran on the photon
def ToggleLED(p, deviceID):
	p.call_function(deviceID, "toggleLED", "");

def UpdateAnalogValue():
	try:
		print("device status: " + donline)
		if(donline == "online"):
			analogValue = (p.get_variable(deviceID, "analogAvgValue"))['result']
		else:
			analogValue = 0
	except Exception as e:
		#print(e)
		print("device must be offline...? setting analogValue to 0")
		analogValue = 0

	labelAnalogVal.configure(text="Analog Value: " + str(analogValue))

	print("analogValue: " + str(analogValue))

	# Setup a 1 second alarm callback to update the analog value
	# that's reading the motor voltage in on the Photon
	labelAnalogVal.after(1000, UpdateAnalogValue)

def UpdateDeviceStatus():
	print("Updating device status value...")
	global donline
	device_list = p.get_device_list();
	isOnline = device_list[0]['online']
	dlastseen = device_list[0]['last_heard']
	dname = device_list[0]['name']
	deviceID = device_list[0]['id']

	if isOnline:
		donline = "online"
	else:
		donline = "offline"

	labelOnline.configure(text="Device " + dname + " is " + donline)
	labelLastSeen.configure(text="Last seen: " + dlastseen)

	# Setup a 5 second alarm callback to update whether the
	# device is online or not
	labelOnline.after(5000, UpdateDeviceStatus)

# Great, we successfully logged into particle's API!
print("Nice! Particle signed in. Getting device list.")

# Example of how to grab the name of a device on your account
device_list = p.get_device_list()
print("Device List: " + str(device_list))
dname = device_list[0]['name']
deviceID = device_list[0]['id']

# Create GUI Window
window = tk.Tk()

# Button that calls the cloud function ToggleLED that toggles the photon's onboard LED
toggleLEDButton = tk.Button(window, text="Toggle LED", command = lambda: ToggleLED(p, deviceID))

labelOnline = tk.Label()
labelLastSeen = tk.Label()
labelAnalogVal = tk.Label()
labelOnline.pack()
labelLastSeen.pack()
labelAnalogVal.pack()
toggleLEDButton.pack()

UpdateDeviceStatus()
UpdateAnalogValue()

window.mainloop()