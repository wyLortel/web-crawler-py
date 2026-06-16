# csv ,로 여러 자료를 넣을수있음 ,가 엑셀 한칸이라 생각
f = open( 'data.csv' , 'w')
f.write('김 , 이 , 박')
f.write('\n김 , 이 , 박')
f.close()


리스트 = ['삼성전자' , '카카오' , '네이버' , '신풍제약']

li = open('list.txt' , 'w')
li.write('삼성전자\n카카오\n네이버\n신풍제약')
li.close()

gugu = open('gugu.txt' , 'w')

for i in range(2 , 4+1):
  for j in range(1,9+1):
    gugu = open('gugu.txt' , 'a')
    gugu.write(str(i * j) + '\n')

