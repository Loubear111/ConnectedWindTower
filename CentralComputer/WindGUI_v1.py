import particle # This is the particle.py file that NEEDS to be
				# in the same directory as this file.
import json
import tkinter as tk
import numpy as np


online_status = []
photon_names = []
dlastseen = []
dserial = []
name_labels = []
current_angles = []
current_angle_display = []
gen_powers = []
angle_entries = []
set_btns = []
p = None
device_list = None
data_collect = True

# Try to login to the particle cloud service
try:

	'''
	*** ENTER YOUR PARTICLE ACCOUNT DETAILS HERE ***
	'''
	p = particle.Particle("louisbarrett98@gmail.com", "Toast795")
	device_list = p.get_device_list()
except TypeError as e:
	print(e)
	print("**Error logging in, check your credentials**")
	exit()


#set all initial angles to zero
current_angles = np.zeros(len(device_list))

for device in device_list:
	if device['online']:
		online_status.append('online')

	else:
		online_status.append('offline')
	dlastseen.append(device['last_heard'])
	dserial.append(device['id'])
	photon_names.append(device['name'])


# Create GUI Window
window = tk.Tk()
window.columnconfigure(0, minsize=400)
window.rowconfigure([0,len(device_list)], minsize=3)

#title
top_frame = tk.Frame(master=window)
top_frame.grid(row=0, column=0, sticky='ns')
top_label = tk.Label(master=top_frame, text="Wind Farm Controller", font='Helvetica 18 bold')
top_label.pack(side=tk.LEFT, fill=tk.Y, padx=15, ipadx=15, pady=15)
data_toggle_btn = tk.Button(master=top_frame, text="Toggle Data Collection", height=2, command= lambda: toggleDataCollect())
data_toggle_btn.pack(side=tk.LEFT, padx=0, pady=10)
data_toggle_label = tk.Label(master=top_frame, text="On", font='Helvetica 14', background="green")
data_toggle_label.pack(side=tk.LEFT, padx=5)


#each photon has its own frame in tk
photon_frames = []

def draw_initial_grid():
	for i in range(len(device_list)):
		print(str(i))
		photon_frames.append(tk.Frame(master=window, highlightbackground="black", highlightthickness=1, borderwidth=5, height=20))
		photon_frames[i].grid(row=i+1, column=0, sticky='ns')

		#name and online
		if online_status[i] == 'online':
			color = 'green'
		else:
			color = 'red'
		name_label = tk.Label(master=photon_frames[i], text=(photon_names[i] + '\n' + online_status[i]), background=color) 
		name_label.pack(side = tk.LEFT, fill=tk.Y, padx=3)
		name_labels.append(name_label)

		#current angle
		current_angle = tk.Label(master=photon_frames[i], text=("current angle\n0"))
		current_angle.pack(side = tk.LEFT, fill=tk.Y, padx=3)
		current_angle_display.append(current_angle)

		#generated power
		gen_power = tk.Label(master=photon_frames[i], text=("Power Generating\n0"))
		gen_power.pack(side = tk.LEFT, fill=tk.Y, padx=3)
		gen_powers.append(gen_power)

		#angle entry
		label = tk.Label(master=photon_frames[i], text="Angle")
		angle_var = tk.StringVar()
		angle_entry = tk.Entry(master=photon_frames[i], textvariable = angle_var, width=10)
		angle_entry.insert(0, "0")
		angle_entries.append(angle_var)
		label.pack()
		angle_entry.pack(side=tk.LEFT)

		#set angle button
		set_btns.append(tk.Button(master=photon_frames[i], text="set", width=3, height=1, relief=tk.GROOVE, command= lambda i=i: setAngle(i)))
		set_btns[i].pack(side=tk.LEFT, padx=3, ipadx=3)

def setAngle(i):
	new_angle = angle_entries[i].get()
	print("Setting angle for: " + str(i))
	print("New angle: " + str(new_angle))
	#check that a number was entered
	if new_angle.isdecimal():
		new_angle = int(new_angle)%360
		curr_angle = current_angles[i]

		signed_diff = 0
		raw_diff = (curr_angle - new_angle) if curr_angle > new_angle else (new_angle-curr_angle)
		mod_diff = raw_diff % 360

		if(mod_diff > 180):
			signed_diff = 360 - mod_diff
			if(new_angle>curr_angle):
				signed_diff = signed_diff * -1
		else:
			signed_diff = mod_diff
			if(curr_angle>new_angle):
				signed_diff = signed_diff * -1

		# This should move stepper with a signed number
		# Negative signifies motor moving counter clockwise
		# Positive signifies motor moving clockwise
		print("Moving stepper: " + str(signed_diff))
		p.call_function(dserial[i], "rotateStepper", str(signed_diff))

	#update current angle in display and global variable
	current_angle_display[i].configure(text="current angle\n" + str(new_angle))
	current_angles[i] = new_angle

	#set entry to 0
	angle_entries[i].set("0")

def toggleDataCollect():
	global data_collect
	data_collect = not(data_collect)

	if(data_collect):
		data_toggle_label.configure(text="On", background="green")
	else:
		data_toggle_label.configure(text="Off", background="yellow")

def UpdateAnalogValue():
	# Update each device's analog value, if data collection is on
	for i in range(len(device_list)): 
		if(data_collect):
			try:
				#print(i)
				#print("device status: " + online_status[i])
				if(online_status[i] == "online"):
					analogValue = (p.get_variable(dserial[i], "analogAvgValue"))['result']
					name_labels[i].configure(background="green")
				else:
					name_labels[i].configure(background="red")
					analogValue = 0
			except Exception as e:
				print("exception in UpdateAnalogValue")
				print(e)
				print("device must be offline...? setting analogValue to 0")
				analogValue = 0

			gen_powers[i].configure(text="Power Generating\n" + str(analogValue))
		else:
			name_labels[i].configure(background="yellow")
			gen_powers[i].configure(text="Power Generating\n" + "N/A")

		#print("analogValue: " + str(analogValue))

	# Setup a 3 second alarm callback to update the analog value
	# that's reading the motor voltage in on the Photon
	gen_powers[i].after(3000, UpdateAnalogValue)

def UpdateDeviceStatus():
	# Update each device's online status, if data collection is on
	global online_status
	global device_list
	global name_labels

	if(data_collect):
		device_list = p.get_device_list()

	for i in range(len(device_list)):
		isOnline = device_list[i]['online']
		dlastseen = device_list[i]['last_heard']
		dname = device_list[i]['name']
		deviceID = device_list[i]['id']

		if isOnline:
			online_status[i] = "online"
		else:
			online_status[i] = "offline"

		name_labels[i].configure(text=(photon_names[i] + '\n' + online_status[i]))
		#labelLastSeen.configure(text="Last seen: " + dlastseen)

	# Setup a 5 second alarm callback to update whether the
	# device is online or not
	name_labels[i].after(5000, UpdateDeviceStatus)


draw_initial_grid()
UpdateDeviceStatus()
UpdateAnalogValue()

window.mainloop()
