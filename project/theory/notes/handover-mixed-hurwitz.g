# Primitive perfect quotients at the (2,3,7) signature.
# GAP 4.12.1 and PrimGrp 3.4.4. No other optional package is needed.
if LoadPackage("primgrp")<>true then Error("PrimGrp required"); fi;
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
Print("HURWITZ CHECK PASSED\n");
QUIT;
