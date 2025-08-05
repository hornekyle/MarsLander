import math


class Ship:
	ge = 9.81 # m/s²
	g0 = 0.38*ge
	
	Vₘₐₓ = 5.0 # m/s
	Aₘₐₓ = g0
	
	Mₛ = 5000.0 # kg
	Mₚ = 300.0 # kg
	
	Tᵤ = 10.0E3 # N
	Tᵥ = 50.0E3 # N
	Bᵤ = 30.0 # kg/s
	Bᵥ = 60.0 # kg/s
	
	Lₛ = 1.0 # m
	dₛ = 8.0E3 # N/(m/s)
	dₜ = 8.0E3 # N/(m/s)
	kₛ = (Mₚ+Mₛ)*g0/Lₛ
	
	def __init__(self,x=None,y=None,u=0,v=0):
		self.x = x if x else 0.0 # m
		self.y = y if y else 20.0 # m
		self.u = u # m/s
		self.v = v # m/s
		self.mₚ = self.Mₚ
		
		self.left = False
		self.right = False
		self.up = False
		
		self.dead = False
	
	def gear(self):
		δ = self.y if self.y<self.Lₛ else self.Lₛ
		return δ
	
	def fire(self,thruster,state):
		if thruster=='Left': self.left = state
		if thruster=='Right': self.right = state
		if thruster=='Up': self.up = state
		
		if self.mₚ<=0:
			self.left = False
			self.right = False
			self.up = False
	
	def step(self,Δt):
		if self.dead:
			self.u = 0.0
			self.v = 0.0
			return
		
		χₒ = [self.x,self.y,self.u,self.v,self.mₚ]
		dχₒdt = self.compute_dχdt(*χₒ)
		
		χₑ = [χ+dχdt*Δt for (χ,dχdt) in zip(χₒ,dχₒdt)]
		dχₑdt = self.compute_dχdt(*χₑ)
		
		χₙ = [χ+(dχₒ+dχₑ)*Δt/2 for (χ,dχₒ,dχₑ) in zip(χₒ,dχₒdt,dχₑdt)]
		
		x,y,u,v,mₚ = χₙ
		self.x,self.y = x,y
		self.u,self.v = u,v
		self.mₚ = mₚ
	
	def check_dead(self,x,y,u,v,ax,ay):
		A = math.sqrt(ax**2+ay**2)
		flag = y>-self.Lₛ and not self.dead
		return not flag
	
	def compute_dχdt(self,x,y,u,v,mₚ):
		ax,ay = self.compute_dUdt(x,y,u,v,mₚ)
		self.dead = self.check_dead(x,y,u,v,ax,ay)
		
		dmₚdt = self.compute_dmₚdt(mₚ)
		dχdt = [u,v,ax,ay,dmₚdt]
		return dχdt
	
	def compute_dUdt(self,x,y,u,v,mₚ):
		m = self.Mₛ+mₚ
		
		Fₗ = -self.Tᵤ if self.left and mₚ>0 else 0.0
		Fᵣ = +self.Tᵤ if self.right and mₚ>0 else 0.0
		Fₜ =  self.dₜ*u if y<self.Lₛ else 0.0
		Fx = Fₗ+Fᵣ-Fₜ
		
		Fg = m*self.g0
		Fᵥ = self.Tᵥ if self.up and mₚ>0 else 0.0
		Fₛ = self.kₛ*(self.Lₛ-y)-v*self.dₛ if y<self.Lₛ else 0.0
		Fy = Fᵥ+Fₛ-Fg
		
		ax,ay = Fx/m,Fy/m
		return ax,ay
	
	def compute_dmₚdt(self,mₚ):
		dmₚdt = 0.0
		if mₚ>0:
			dmₚdt -= self.Bᵤ if self.left else 0.0
			dmₚdt -= self.Bᵤ if self.right else 0.0
			dmₚdt -= self.Bᵥ if self.up else 0.0
		return dmₚdt
