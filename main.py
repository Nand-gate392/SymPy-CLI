from sympy import *
import sys

if __name__=="__main__":
    while True:
        try:
            Input=input(">>>")
            s=Input.split()
            cmd=s[0]
            if cmd=="quit":
                break
            elif cmd=="symb":
                tmp=s[1].split(',')
                for i in tmp:
                    exec("%s=Symbol(i)"%i)
                print("symbol %s %s created."%(', '.join(tmp),'is' if len(tmp)<=1 else 'are'))
            elif cmd=="solve":
                eq=s[1].split('=')
                print(solveset(Eq(eval(eq[0]),eval(eq[1])),s[2]))
            elif cmd=="mtrx":#mtrx A 2,3
                _n,_m=map(int,s[2].split(','))
                exec("%s=zeros(_n,_m)"%s[1])
                print("matrix %s is created."%s[1])
            else:
                exec(Input)
        except:
            print(sys.exc_info()[0].__name__,sys.exc_info()[1],sep=':')
