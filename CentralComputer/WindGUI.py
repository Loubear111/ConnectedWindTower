import particle
import json
import tkinter as tk

p = None

# Try to login to the particle cloud service
try:
	p = particle.Particle("louisbarrett98@gmail.com", "YourPasswordHere")
except TypeError as e:
	print(e)
	print("**Error logging in, check your credentials**")
	exit()

# Great, we successfully logged into particle's API!
print("Nice! Particle signed in. Getting device list.")

# Example of how to grab the name of a device on your account
device_list = p.get_device_list()
print("Device List: " + str(device_list))
dname = device_list[0]['name']
print(dname)

donline = device_list[0]['online']
dlastseen = device_list[0]['last_heard']

if donline:
	donline = "online"
else:
	donline = "offline"

# Create GUI Window
window = tk.Tk()

label1 = tk.Label(text="Device " + dname + " is " + donline)
label2 = tk.Label(text="Last seen: " + dlastseen)
label1.pack()
label2.pack()

window.mainloop()