import tkinter as tk
import tkinter.ttk as ttk
from tkinter import font as tkFont
import math


class Drift(tk.Canvas):
	def __init__(self,*args,mag=1,px=200,**kwargs):
		color = ttk.Style().lookup('TFrame','background')
		tk.Canvas.__init__(self,*args,**kwargs,background=color,width=px,height=px)
		
		self.mag = mag
		self.build_geometry()
	
	def build_geometry(self):
		self.outer = self.create_oval(0,0,0,0,width=3,fill='#FFAAAA',outline='#FF3333')
		self.inner = self.create_oval(0,0,0,0,width=3,fill='#FFFFAA',outline='#EEEE66')
		self.bound = self.create_oval(0,0,0,0,width=3,fill='#AAFFAA',outline='#33FF33')
		
		font = tkFont.Font(size=20)
		self.dot = self.create_text(0,0,text='+',anchor='center',font=font,fill='black')
	
	def update(self,u,v):
		w = self.winfo_width()
		h = self.winfo_height()
		
		def project(u,v):
			V = math.sqrt(u**2+v**2)
			
			r = math.atan(0.1*V)/(math.pi/2)
			θ = math.atan2(v,u)
			
			ξ = r*math.cos(θ)
			η = r*math.sin(θ)
			
			x = w*(0.8*ξ+1)/2
			y = (h-w*0.8*η)/2
			
			return x,y
		
		def set_ring(item,scale):
			V = scale*self.mag
			xₗ,__ = project(-V, 0)
			xₕ,__ = project( V, 0)
			__,yₕ = project( 0,-V)
			__,yₗ = project( 0, V)
			self.coords(item,xₗ,yₗ,xₕ,yₕ)
		
		x,y = project(u,v)
		self.coords(self.dot,x,y)
		
		set_ring(self.outer,1.0E9)
		set_ring(self.inner,4.0E0)
		set_ring(self.bound,1.0E0)
