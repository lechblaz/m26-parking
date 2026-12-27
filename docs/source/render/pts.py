# walk-through viewpoints: id -> (s, d, eye height above ground datum, label)
P={}
road=[(-24.5,19.4,'ul. Mierosławskiego, at the way in'),(-14.5,19.3,'Way in, beside the café terrace'),(-5.5,19.0,'Road at Mierosławskiego 19'),(4,18.8,'Road at no. 28'),(12.5,18.7,'Road at no. 28, before the diagonal'),(21,16.9,'Road at no. 26'),(29.5,17.2,'Road in front of the delivery bay'),(38.5,16.8,'Road at no. 24'),(47,15.7,'Start of the bend at no. 24'),(54,11.9,'Angled stretch'),(62,8.9,'Road at no. 22A'),(71,7.8,'Road at no. 22A, parallel spaces'),(80,6.8,'Road at no. 22'),(88.5,5.8,'Road at no. 22, before the exit bend'),(96.2,3.0,'Exit bend'),(97.6,-7,'Exit road beside no. 22'),(97.6,-17,'ul. Mickiewicza, at the way out')]
for i,(s,d,l) in enumerate(road):P[f'r{i:02d}']=(s,d,1.65,l)
walk=[(-7.2,13.2,'Passage beside Mierosławskiego 19'),(-7.2,3.6,'Door of Mierosławskiego 19'),(1,1.35,'Walkway at no. 28'),(9.2,1.5,'Door of no. 28'),(18.4,1.35,'Walkway between 28 and 26'),(27.7,1.5,'Door of no. 26'),(37,1.35,'Walkway between 26 and 24'),(46.2,1.5,'Door of no. 24'),(55.4,1.35,'Walkway between 24 and 22A'),(64.8,1.5,'Door of no. 22A'),(74.2,1.35,'Walkway between 22A and 22'),(83.6,1.5,'Door of no. 22'),(93.6,1.2,'Walkway corner at no. 22'),(95.4,-9,'Path to ul. Mickiewicza')]
for i,(s,d,l) in enumerate(walk):P[f'w{i:02d}']=(s,d,1.7,l)
P['c0']=(-13.6,16.75,1.7,'Café terrace');P['b0']=(27.7,9.2,1.7,'Delivery bay on the axis of no. 26')
P['g0']=(5,5.6,1.7,'Garden at no. 28');P['g1']=(47.3,5.2,1.7,'Garden at no. 24')
P['a0']=(-2,13,25,'Above Mierosławskiego 19 and no. 28');P['a1']=(42,16,27,'Above no. 24');P['a2']=(86,10,24,'Above no. 22 and the exit')
K=[(f'r{i:02d}',f'r{i+1:02d}') for i in range(16)]+[(f'w{i:02d}',f'w{i+1:02d}') for i in range(13)]
K+=[('c0','r01'),('c0','w00'),('w00','r02'),('b0','r06'),('b0','w05'),('w09','r10'),('g0','w02'),('g0','w03'),('g1','w07'),('g1','w08'),('w12','r14'),('w13','r16'),('a0','a1'),('a1','a2'),('a0','r02'),('a0','r03'),('a1','r07'),('a1','b0'),('a2','r12'),('a2','r15')]
EVE=[f'w{i:02d}' for i in range(14)]+['c0','b0','g0','r06']  # viewpoints that also have an evening picture
