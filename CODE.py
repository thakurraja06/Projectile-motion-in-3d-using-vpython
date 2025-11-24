from vpython import *

a=float(input("Enter the launch speed (m/s): "))
b=float(input("Enter launch angle from horizontal (degrees): "))
c=float(input("Enter rotation angle in xz-plane for 3D effect: "))
g = 9.8  

scene = canvas(width=1000, height=600, center=vec(0, 5, 0), background=color.white)


ground = box(pos=vec(0,0,0), size=vec(100,0.5,10), color=color.green)
launcher = box(pos=vec(-8,0.5,0), size=vec(1,1,1), color=color.gray(0.5))


ball = sphere(pos=vec(-8,1,0), radius=0.3, color=color.red, make_trail=True)



velocity = a  
theta = radians(b)  
phi = radians(c)    
vx = velocity * cos(theta) * cos(phi)
vy = velocity * sin(theta)
vz = velocity * cos(theta) * sin(phi)
dt = 0.01

while ball.pos.y >= 0:
    rate(100)
    ball.pos.x += vx * dt
    ball.pos.y += vy * dt
    ball.pos.z += vz * dt
    vy -= g * dt  