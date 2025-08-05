from model.Simulation import Simulation
from gui.Window import Window
import os


def main():
	os.system('xset r off')
	
	simulation = Simulation()
	window = Window(simulation)
	window(simulation)
	
	os.system('xset r on')


if __name__=='__main__': main()
