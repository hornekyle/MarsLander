import tkinter as tk
import tkinter.ttk as ttk
import time
import random
import math

from gui.Viewport import Viewport
from gui.Drift import Drift
from model.Ship import Ship


class Window(tk.Tk):
	def __call__(self,simulation):
		self.after(5,self.do_resize,None,simulation)
		self.after(simulation.Δt,simulation.do_step,None,self)
		self.mainloop()
	
	def __init__(self,simulation):
		tk.Tk.__init__(self)
		
		self.build_interface(simulation)
		self.bind_events(simulation)
		self.wm_iconphoto(False,self.viewport.images['Ship'])
	
	def build_interface(self,simulation):
		self.rowconfigure(0,weight=0)
		self.rowconfigure(1,weight=1,minsize=500)
		self.columnconfigure(0,weight=0,minsize=200)
		self.columnconfigure(1,weight=1,minsize=800)
		
		frame = ttk.LabelFrame(self,text='Controls',padding=3)
		frame.grid(row=0,column=0,sticky='nsew',padx=5,pady=3)
		self.build_controls(frame,simulation)
		
		frame = ttk.LabelFrame(self,text='Instruments',padding=3)
		frame.grid(row=1,column=0,sticky='nsew',padx=5,pady=3)
		self.build_instruments(frame,simulation)
		
		frame = ttk.LabelFrame(self,text='Viewport',padding=3)
		frame.grid(row=0,column=1,rowspan=2,sticky='nsew',padx=5,pady=3)
		self.build_viewport(frame,simulation)
	
	def build_controls(self,frame,simulation):
		frame.rowconfigure(0,weight=0)
		frame.rowconfigure(1,weight=0)
		frame.rowconfigure(2,weight=0)
		frame.columnconfigure(0,weight=1)
		
		callback = lambda: simulation.do_pause(None,self)
		button = ttk.Button(frame,text='Pause',command=callback,underline=0)
		button.grid(row=0,column=0,sticky='nsew')
		
		callback = lambda: simulation.do_restart(None,self)
		button = ttk.Button(frame,text='Restart',command=callback,underline=0)
		button.grid(row=1,column=0,sticky='nsew')
		
		callback = lambda: simulation.do_quit(None,self)
		button = ttk.Button(frame,text='Quit',command=callback,underline=0)
		button.grid(row=2,column=0,sticky='nsew')
	
	def build_instruments(self,frame,simulation):
		frame.rowconfigure(0,weight=0)
		frame.rowconfigure(1,weight=0)
		frame.rowconfigure(2,weight=0)
		frame.rowconfigure(3,weight=1)
		frame.rowconfigure(4,weight=1)
		frame.rowconfigure(5,weight=0)
		frame.rowconfigure(6,weight=1)
		frame.rowconfigure(7,weight=1)
		frame.columnconfigure(0,weight=1)
		
		self.propellant = tk.DoubleVar()
		progress = ttk.Progressbar(frame,variable=self.propellant,maximum=simulation.ship.Mₚ)
		progress.grid(row=0,column=0,sticky='nsew')
		label = ttk.Label(frame,text='Propellant')
		label.grid(row=1,column=0,sticky='ns')
		
		ttk.Separator(frame).grid(row=2,column=0,sticky='ew')
		
		self.drift_v = Drift(frame,mag=simulation.ship.Vₘₐₓ)
		self.drift_v.grid(row=3,column=0,sticky='sew')
		label = ttk.Label(frame,text='Velocity')
		label.grid(row=4,column=0,sticky='n')
		
		ttk.Separator(frame).grid(row=5,column=0,sticky='ew')
		
		self.drift_a = Drift(frame,mag=simulation.ship.Aₘₐₓ)
		self.drift_a.grid(row=6,column=0,sticky='sew')
		label = ttk.Label(frame,text='Acceleration')
		label.grid(row=7,column=0,sticky='n')
	
	def build_viewport(self,frame,simulation):
		frame.rowconfigure(0,weight=1)
		frame.columnconfigure(0,weight=1)
		self.viewport = Viewport(frame)
		self.viewport.grid(row=0,column=0,sticky='nsew')
	
	def bind_events(self,simulation):
		callback = lambda event: self.do_resize(event,simulation)
		self.bind('<Configure>',callback)
		
		callback = lambda event: simulation.do_restart(event,self)
		self.bind('r',callback)
		
		callback = lambda event: simulation.do_quit(event,self)
		self.bind('q',callback)
		
		callback = lambda event: simulation.do_pause(event,self)
		self.bind('p',callback)
		self.bind('<space>',callback)
		
		callback = lambda event: simulation.do_key_press(event,self)
		self.bind('<KeyPress>',callback)
		
		callback = lambda event: simulation.do_key_release(event,self)
		self.bind('<KeyRelease>',callback)
	
	def do_resize(self,event,simulation):
		self.do_graphics(event,simulation.ship,simulation.step)
	
	def do_graphics(self,event,ship,step):
		self.propellant.set(ship.mₚ)
		
		χ = [ship.x,ship.y,ship.u,ship.v,ship.mₚ]
		ax,ay = ship.compute_dUdt(*χ)
		self.drift_a.update(ax,ay)
		
		m = ship.Mₛ+ship.mₚ
		V = math.sqrt( ship.kₛ/m*ship.Lₛ**2 )
		self.drift_v.mag = V
		self.drift_v.update(ship.u,ship.v)
		self.viewport.update(ship,step)
