import sys
def g(i,a,b): return f'<linearGradient id="{i}" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
back='M412 430C402 640 394 860 378 1104A19 19 0 0 0 415 1112C440 980 474 860 498 745Z'
hang='M470 312C392 352 326 470 318 660A15 15 0 0 0 347 668C362 580 384 530 412 488Z'
body='M406 470C404 390 416 310 480 310C524 310 540 348 543 425C547 560 566 700 574 860C579 960 583 1040 587 1108A19 19 0 0 1 550 1114C532 1000 512 870 482 740C440 640 408 570 406 470Z'
reach='M452 392C452 326 536 322 549 388C566 474 640 527 750 532A19 19 0 0 1 750 570C606 574 470 512 452 392Z'
def fig(p,t): return f'<g transform="{t}"><path d="{back}" fill="url(#{p}b)"/><path d="{hang}" fill="url(#{p}a)"/><path d="{body}" fill="url(#{p}f)"/><path d="{reach}" fill="url(#{p}r)"/><circle cx="498" cy="222" r="63" fill="url(#{p}f)"/></g>'
S=.33;X=600-760*S;Y=560-1118*S
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 640" width="1500" height="640"><defs>
{g('gf','#F8DC93','#F2BF6C')}{g('ga','#F0C679','#E9AE60')}{g('gb','#DE9C52','#F1BC68')}{g('gr','#FBE5A6','#F5CB7C')}
{g('cf','#FCEEE2','#F8DFC9')}{g('ca','#F0CDBF','#EDBFB0')}{g('cb','#E9AFA3','#F0C2B2')}{g('cr','#FFF6EE','#FBE6D6')}
<linearGradient id="r" gradientUnits="userSpaceOnUse" x1="0" x2="900"><stop stop-color="#A4485A" stop-opacity="0"/><stop offset=".5" stop-color="#A95263" stop-opacity=".6"/><stop offset="1" stop-color="#DE9A8E" stop-opacity=".9"/></linearGradient>
<linearGradient id="k" gradientUnits="userSpaceOnUse" x1="0" x2="900"><stop stop-color="#E9A98F" stop-opacity="0"/><stop offset=".45" stop-color="#EDB596" stop-opacity=".8"/><stop offset="1" stop-color="#F8DDC4"/></linearGradient>
<linearGradient id="c" gradientUnits="userSpaceOnUse" x1="150" x2="900"><stop stop-color="#A5505A"/><stop offset=".4" stop-color="#EBB391"/><stop offset=".65" stop-color="#F5D2AE"/><stop offset="1" stop-color="#F0BE9C"/></linearGradient>
{g('h','#4F1535','#3A0F2C')}<radialGradient id="s"><stop stop-color="#A5483F" stop-opacity=".6"/><stop offset="1" stop-color="#A5483F" stop-opacity="0"/></radialGradient></defs>
<path d="M0 600C230 570 330 420 520 340C660 285 780 235 900 190C1080 122 1280 90 1500 95V175C1280 170 1090 205 910 285C800 334 690 362 560 420C400 500 300 610 110 640H0Z" fill="url(#r)"/><path d="M0 600C230 570 330 420 520 340C660 285 780 235 900 190C1080 122 1280 90 1500 95" fill="none" stroke="url(#k)" stroke-width="1.6"/>
<path d="M330 640C440 600 540 582 650 578C760 574 830 566 900 545C1080 490 1260 420 1500 415V640Z" fill="url(#h)"/>
<path d="M150 640C290 580 430 548 600 545C720 543 820 536 900 508C1080 440 1260 380 1500 385V415C1260 420 1080 490 900 545C830 566 760 574 650 578C540 582 440 600 330 640Z" fill="url(#c)"/><path d="M330 640C440 600 540 582 650 578C760 574 830 566 900 545C1080 490 1260 420 1500 415" fill="none" stroke="#FBE3B8" stroke-width="2.2"/>
<ellipse cx="516" cy="561" rx="56" ry="6" fill="url(#s)"/><ellipse cx="688" cy="560" rx="56" ry="6" fill="url(#s)"/>
<g transform="translate({X:.1f} {Y:.1f}) scale({S})">{fig('c','translate(1520 0) scale(-1 1)')}{fig('g','translate(0 0)')}</g></svg>'''
open(sys.argv[1],'w').write(svg.replace('\n',''))
