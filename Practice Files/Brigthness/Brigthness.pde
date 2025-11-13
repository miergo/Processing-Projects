int barWidth = 10;
int lastBar = -1;

void setup(){
  size(500,500);
  colorMode(HSB, width, 100, height);
  noStroke();
  background(0);

}

void draw(){
  int whichBar = (mouseX)/ barWidth;
  if(whichBar != lastBar){
    int barX = whichBar * barWidth;
    fill(barX, 500, mouseY);
    rect(barX, 10, barWidth, height);
    lastBar = whichBar;
  }

}
