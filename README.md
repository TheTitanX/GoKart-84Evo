# GoKart for the TI-84 Evo

A Python remake of Mike Brunner's original GoKart. Steer along a scrolling road in 50cc, 100cc, or 150cc and avoid oil slicks. A slick can make the kart skid or briefly disable the controls. Going off the road ends the run and brings out the ambulance.

Choose Classic for the 1998-style black-on-white, 8-row by 16-column race. A vertical ASCII traffic light starts the race, and numbered dashed lines mark each stage as they scroll past the colon walls. Steer one character cell at a time and watch for the asterisk crash and the `[+b` ambulance. The Classic road has no oil slicks.

See the [GoKart83 repository](https://github.com/TheTitanX/GoKart83) for the original TI-83 edition.

## TI-84 Evo

Send `gokart.py` through TI Connect Evo and open it in the calculator's Python App. The calculator supplies its own `ti_draw` and `ti_system` modules, so transfer only the game file.

## Desktop

Run `python gokart.py` from the repository with Python 3 and Tkinter installed. The included `ti_draw.py` and `ti_system.py` provide the desktop graphics and keyboard controls.

| Action | TI-84 Evo | Desktop |
| --- | --- | --- |
| Choose a mode | 1, 2, 3, or 4 (Classic) | 1, 2, 3, or 4 (Classic) |
| Start or resume | ENTER | Enter |
| Steer | Left and right arrows | Left and right arrows |
| Pause | 2nd | Space |
| End the race and show the score | CLEAR | Esc |
| Return to class selection from results | ENTER | Enter |
| Quit from class selection | CLEAR | Esc |
