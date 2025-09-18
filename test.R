# Simple plot example in R
x <- 1:10
y <- x^2

plot(
  x, y,
  type = "b",                # both points and lines
  col = "pink",              # line color
  pch = 19,                  # solid circle points
  main = "Simple Plot Example",
  xlab = "X values",
  ylab = "Y = X squared"
)