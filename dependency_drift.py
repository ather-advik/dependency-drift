from importlib import metadata
from packaging.requirements import Requirement
from packaging.version import Version

def inspect(requirements, installed=None):
 installed=installed or {d.metadata['Name'].lower():d.version for d in metadata.distributions() if d.metadata.get('Name')}
 result=[]
 for raw in requirements:
  req=Requirement(raw); name=req.name.lower(); current=installed.get(name)
  if current is None: state='missing'
  elif req.specifier and Version(current) not in req.specifier: state='version_mismatch'
  else: state='satisfied'
  result.append({'requirement':raw,'installed':current,'state':state})
 return result
