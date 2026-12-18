import json
L=[ (0.00,"Dosta güvəndim, inandım,"),(2.78,"Bunlar boş yerə gəlmir başıma"),
 (5.32,"Yazdın hər şeyi yaddaşıma,"),(7.36,"Ona görə hər kəsə yadlaşıram"),
 (9.76,"Bir anda dayandım, ayıldım,"),(12.02,"Deyəsən nəsə gəlmir xoşuva"),
 (14.34,"Hər səfərində savaşdım özümlə,"),(16.82,"Daha həyatla mırtdaşıram"),
 (19.30,"Bir günüm əvəzdi min aya,"),(21.62,"Bu boyda dünyada tənhayam"),
 (23.90,"Sevdim, düşdüm bəlaya,"),(26.20,"Başıma gələnlər"),(27.56,"vay vay vay vay vay"),
 (30.00,"Vay vay vay vay vay"),(32.00,"Vay vay vay vay vay"),
 (35.00,"Başıma gələnlər"),(36.68,"Vay vay vay vay vay"),(38.52,"Vay vay vay vay vay"),(40.60,"Vay vay vay vay vay"),
 (44.50,"Başıma gələnlər"),(45.82,"Vay vay vay vay vay")]
out=[]
for i,(t,s) in enumerate(L):
  ws=s.split(); nt=L[i+1][0] if i+1<len(L) else t+1.8
  out.append({'t':t,'words':[{'text':w,'t':round(t+(nt-t-0.4)*k/len(ws),2)} for k,w in enumerate(ws)]})
json.dump({'lines':out},open('lines_in.json','w'),ensure_ascii=False)
