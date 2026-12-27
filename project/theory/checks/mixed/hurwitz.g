# Primitive perfect quotients at the (2,3,7) signature.
# GAP 4.12.1, PrimGrp 3.4.4 and TransGrp 3.6.5.
if LoadPackage("primgrp")<>true then Error("PrimGrp required"); fi;
if LoadPackage("transgrp")<>true then Error("TransGrp required"); fi;
Accepted:=[];;
CheckPrimitive:=function(L,d,i)
 local P,X,x,y,allowed,b,g,SizeClass;
 if Size(L)>=Factorial(d)/2 then
   # A subgroup of index at most two is symmetric or alternating.
   # Only A_d with d >= 5 is perfect. An involution class with
   # an even number of transpositions does not split there.
   if d>=5 then
     for b in [2..Int(d/2)] do
       if b mod 2=0 then
         SizeClass:=Factorial(d)/(2^b*Factorial(b)*Factorial(d-2*b));
         if IsInt(441/SizeClass) then Error("unexpected alternating case");fi;
       fi;
     od;
   fi;
   return;
 fi;
 if not IsPerfectGroup(L) then return;fi;
 P:=SylowSubgroup(L,2);
 X:=Filtered(Elements(Center(P)),
          a->Order(a)=2 and IsInt(441/Size(ConjugacyClass(L,a))));
 for x in X do
   allowed:=false;
   for y in Enumerator(L) do
     if y^3=() and (x*y)^7=() and Size(Group([x,y]))=Size(L) then
       allowed:=true;break;
     fi;
   od;
   if not allowed then continue;fi;
   if not IsSimpleGroup(L) then Error("unexpected nonsimple group");fi;
   if not ForAll(Elements(P),h->Order(h)<>2 or IsConjugate(L,x,h)) then
     Error("more than one involution class");
   fi;
   if not (Size(P)=8 and (IsDihedralGroup(P) or IsElementaryAbelian(P))) then
     Error("unexpected Sylow group");
   fi;
   AddSet(Accepted,[d,i,Size(L),Size(ConjugacyClass(L,x))]);
 od;
end;;
for degree in Filtered(DivisorsInt(441),d->d>1) do
 for idx in [1..NrPrimitiveGroups(degree)] do
   CheckPrimitive(PrimitiveGroup(degree,idx),degree,idx);
 od;
od;
Print("Permitted primitive images ",Accepted,"\n");
if Accepted<>[[7,5,168,21],[9,8,504,63]] then Error("unexpected output");fi;

# A nonsimple perfect almost simple image P must have a nontrivial
# simple quotient of P/T. In that case [T:C_T(s)] divides 21.
# The involution s induces a permutation fixing 1 on T/C_T(s)
# and centralizing the point stabilizer. Test only outer involutions.
OuterCases:=[];;
CheckOuter:=function(T,d,j)
 local C,U,bad;
 if not IsPerfectGroup(T) or not IsSimpleGroup(T) then return;fi;
 C:=Stabilizer(T,1);
 U:=Centralizer(Stabilizer(SymmetricGroup(d),1),C);
 bad:=Filtered(Elements(U),s->Order(s)=2 and T^s=T and not s in T);
 Add(OuterCases,[d,j,Size(U),Length(bad)]);
 if Length(bad)>0 then
   if Size(T)<>2520 or Size(AutomorphismGroup(T))<>5040 then
     Error("a possible nontrivial perfect outer image remains");
   fi;
 fi;
end;;
for degree in [3,7,21] do
 for idx in [1..NrTransitiveGroups(degree)] do
   CheckOuter(TransitiveGroup(degree,idx),degree,idx);
 od;
od;
Print("Outer involution tests ",OuterCases,"\n");
if OuterCases<>[[7,5,2,0],[7,6,1,0],[21,14,128,0],[21,33,2,1],
               [21,67,1,0],[21,163,1,0]] then
 Error("unexpected transitive catalogue or outer action");
fi;
Print("HURWITZ CHECK PASSED\n");
QUIT;
