import ast
ops={ast.Add:'+',ast.Sub:'-',ast.Mult:'*',ast.Div:'/'}
def show(n):
    return repr(float(n.value)) if isinstance(n,ast.Constant) else f"({show(n.left)} {ops[type(n.op)]} {show(n.right)})"
def val(n):
    if isinstance(n,ast.Constant): return float(n.value)
    a,b=val(n.left),val(n.right)
    return {'+':lambda:a+b,'-':lambda:a-b,'*':lambda:a*b,'/':lambda:a/b}[ops[type(n.op)]]()
good=["(1+3)*7","1 + 2 * 3 - 4 / 5","100 / 5 / 2 - 3 - 4","2*(3.5 - (1 + 0.25)) / 0.1","((((7))))"]
# The problem places are written by hand, as the index of a character.
bad=[("2 * (3 + 4",10,"a `)` goes here"),("1 + * 2",4,"a number or `(` goes here"),("1 2",2,"an operator goes here"),("3 + 1.2.3",4,"a number or `(` goes here"),("",0,"a number or `(` goes here"),("5 / (2 - 2)",2,"this divides by zero")]
for t in good:
    n=ast.parse(t,mode='eval').body
    print(t,"= "+show(n),"= "+repr(val(n)),sep="\n")
for t,i,m in bad: print(t," "*i+"^ "+m,sep="\n")
