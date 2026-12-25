"""drops the dead halves «X if 0 else Y» from a module: python3 clean0.py file"""
import ast,sys
class T(ast.NodeTransformer):
    def visit_IfExp(s,n):
        s.generic_visit(n)
        if isinstance(n.test,ast.Constant) and not n.test.value: return n.orelse
        return n
for f in sys.argv[1:]:
    t=T().visit(ast.parse(open(f).read()))
    class E(ast.NodeTransformer):
        def visit_Expr(s,n): return None if isinstance(n.value,ast.Constant) and n.value.value is None else n
    t=E().visit(t);o=ast.unparse(ast.fix_missing_locations(t))
    # short statements of one block back on one line where they are short
    open(f,'w').write(o+'\n');print(f,o.count('if 0 else'),len(o.splitlines()))
