import particle
import json
import tkinter as tk

p = None

# Try to login to the particle cloud service
try:
	p = particle.Particle("louisbarrett98@gmail.com", "Toast795")
except TypeError as e:
	print(e)
	print("**Error logging in, check your credentials**")
	exit()

# Function to call the cloud function toggleLED that is ran on the photon
def ToggleLED(p, dserial):
	p.call_function(dserial, "toggleLED", "");

# Great, we successfully logged into particle's API!
print("Nice! Particle signed in. Getting device list.")

# Example of how to grab the name of a device on your account
device_list = p.get_device_list()
print("Device List: " + str(device_list))
dname = device_list[0]['name']
dserial = device_list[0]['id']
print(dname)

# Uses the name of the device to check if it is online currently
donline = device_list[0]['online']
dlastseen = device_list[0]['last_heard']

if donline:
	donline = "online"
else:
	donline = "offline"

# Reads the value of a cloud variable!
analogValue = (p.get_variable(dserial, "analogValue"))['result']
print(analogValue)

# Create GUI Window
window = tk.Tk()

# Button that calls the cloud function ToggleLED that toggles the photon's onboard LED
toggleLEDButton = tk.Button(window, text="Toggle LED", command = lambda: ToggleLED(p, dserial))

label1 = tk.Label(text="Device " + dname + " is " + donline)
label2 = tk.Label(text="Last seen: " + dlastseen)
label3 = tk.Label(text="Analog Value: " + str(analogValue))
label1.pack()
label2.pack()
label3.pack()
toggleLEDButton.pack()

window.mainloop()