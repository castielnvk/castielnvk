B=60/130;F=30;G='new/';N=14;P=N//2
W,H=1080,1350
D,A,K,X,V,S_='x9z2dey','xbv2nc6','xakdemq','xc1hs9u','xbvjo1q','xbutju6_a'
# src, in, beats, (x,y,w,h), transition in. Crops wider than 4:5 fade into the dark caption area.
v=(577,60,766,958);x=(128,0,768,960);p=(664,0,864,1080)
L=[(A,65.0,4,(718,0,864,1080),None),(V,24.45,2,v,"zoom"),(X,139.4,3,x,"blade"),(D,400.6,3,(648,0,704,880),"whip"),(K,84.2,3,(1056,160,864,690),"blade"),
(V,34.4,3,v,"star"),("xake4uu",57.2,4,p,"subj"),(A,78.4,4,(578,0,864,1080),"zoom"),(X,102.2,4,x,"whip"),(V,26.4,2,v,"zoom"),
(D,395.36,3,(450,0,704,880),"star"),(V,61.0,2,v,"zoom"),(X,117.2,2,x,"whip"),(D,410.6,3,(648,0,704,880),"blade"),
(A,69.6,3,(628,0,864,1080),"whip"),(V,28.6,2,v,"zoom"),("xake4uu",121.5,3,p,"subj"),(D,463.6,4,(450,0,704,880),"whip"),(S_,994.95,6,(640,0,864,796),"blade")]
S=[round(sum(x[2] for x in L[:i])*B*F) for i in range(len(L)+1)]
fade=lambda i:round(L[i][3][3]*W/L[i][3][2]) if L[i][3][3]*W/L[i][3][2]<H-20 else 0
