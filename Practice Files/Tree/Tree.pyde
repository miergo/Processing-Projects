def setup():
    size(640, 360)
    
def draw():
    background(0)
    frameRate(120)
    stroke(255,0,0)
    
    a = (mouseX / float(width))*360
    
    translate(width / 2,height)
    
    line(0,0,0,-120)
    
    translate(0, -120)
    
    branch(120, radians(a))
    
def branch(h, theta):
    h *=0.66
    
    if h>3:
        pushMatrix()
        rotate(theta)
        line(0, 0, 0, -h)
        translate(0, -h)
        branch(h, theta)
        popMatrix()
        with pushMatrix():
            rotate(-theta)
            line(0, 0, 0 , -h)
            translate(0, -h)
            branch(h, theta)
