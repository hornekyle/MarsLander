import tkinter as tk
from tkinter import font as tkFont
import importlib.resources as resources


class Viewport(tk.Canvas):
	def __init__(self,*args,**kwargs):
		tk.Canvas.__init__(self,*args,**kwargs,background='black')
		
		self.build_items()
		self.build_geometry()
	
	def build_items(self):
		self.data = {}
		self.images = {}
		self.items = {}
		
		for name in ['Landscape','Left','Right','Up','Gear','Ship','Wreck']:
			self.data[name] = resources.read_binary('resources',f'{name}.png')
			self.images[name] = tk.PhotoImage(data=self.data[name])
			self.items[name] = self.create_image(0,0,image=self.images[name],anchor='s')
			
			if name!='Landscape': continue
			self.items['Ground'] = self.create_line(-10,0,5000,0,width=20,fill='orange')
		
		font = tkFont.Font(size=36)
		self.items['Pause'] = self.create_text(0,0,text='Paused',anchor='center',fill='orange',font=font)
	
	def build_geometry(self):
		self.W = 50
		self.H = None
	
	def update(self,ship,step):
		w = self.winfo_width()
		h = self.winfo_height()
		self.H = (self.W/w)*h
		
		def project(x,y):
			i = w/2+x/self.W*w
			j = h-y/self.H*h
			return i,j
		
		def position(tag,x,y):
			iₒ,jₒ = self.coords(tag)[:2]
			iₙ,jₙ = project(x,y)
			self.move(tag,iₙ-iₒ,jₙ-jₒ)
		
		position(self.items['Landscape'],0,0)
		position(self.items['Ground'],-1.1*self.W/2,0)
		
		names = ['Left','Right','Up','Gear','Ship','Wreck']
		flags = [ship.left,ship.right,ship.up,True,True,ship.dead]
		delta = [0,0,0,-ship.gear(),0,0]
		for (name,flag,δ) in zip(names,flags,delta):
			position(self.items[name],ship.x,ship.y+δ)
			self.itemconfigure(self.items[name],state=tk.NORMAL if flag else tk.HIDDEN)
		
		position(self.items['Pause'],0,self.H/2)
		self.itemconfigure(self.items['Pause'],state=tk.NORMAL if not step else tk.HIDDEN)
