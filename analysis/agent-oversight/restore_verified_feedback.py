"""Reconstruct verified GitHub blob from supplied newline-normalized log. No source data distributed."""
import hashlib, pathlib, sys
b=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='cdd83a38715af144bcbe629a472dfd042af21a60b4e24d2545d87e10400107f4'
ix={679,680,1183,5612,5613,6688,15979}
z=b'\n'.join(x+(b'\r' if i in ix else b'') for i,x in enumerate(b.split(b'\n')))+b'\n'
assert len(z)==11843666
assert hashlib.sha1(b'blob '+str(len(z)).encode()+b'\0'+z).hexdigest()=='106070b00557a62a026467d3d967258c9d91c53c'
assert hashlib.sha256(z).hexdigest()=='c3cab98b9396799702ef6a6bcba003f89ab570524ac07f293cad3b8a428535d4'
pathlib.Path(sys.argv[2]).write_bytes(z)
