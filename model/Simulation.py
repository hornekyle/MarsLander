import random
import time

from model.Ship import Ship


class Simulation:
	def __init__(self):
		self.build_physics()
	
	def build_physics(self,rand=True):
		self.Δt = 1000//40
		self.step = False
		if random:
			x = random.gauss(0,4)
			y = max(random.gauss(20,5),10)
			u = random.gauss(0,3)
			v = random.gauss(0,3)
			self.ship = Ship(x,y,u,v)
		else:
			self.ship = Ship()
		self.t = time.time()
	
	def do_restart(self,event,window):
		self.build_physics()
		window.do_graphics(event,self.ship,self.step)
		window.after(self.Δt,self.do_step,None,window)
	
	def do_step(self,event,window):
		if not self.step:
			return
		
		dead = self.ship.dead
		Δt_loop = time.time()-self.t
		self.t += Δt_loop
		self.ship.step(Δt_loop)
		
		window.do_graphics(event,self.ship,self.step)
		Δt_graphics = int(time.time()-self.t)
		
		if not self.ship.dead:
			Δt_wait = self.Δt-Δt_graphics
			window.after(Δt_wait,self.do_step,None,window)
	
	def do_quit(self,event,window):
		window.quit()
	
	def do_pause(self,event,window):
		if self.step:
			self.step = False
			window.do_graphics(event,self.ship,self.step)
		else:
			self.t = time.time()
			self.step = True
			window.do_graphics(event,self.ship,self.step)
			window.after(self.Δt,self.do_step,None,window)
	
	def do_key_press(self,event,window):
		if event.keysym not in ['Left','Right','Up']:
			return
		
		if not self.step:
			self.do_pause(event,window)
		self.ship.fire(event.keysym,True)
	
	def do_key_release(self,event,window):
		if event.keysym not in ['Left','Right','Up']:
			return
		self.ship.fire(event.keysym,False)
