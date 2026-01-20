from rdkit import Chem
from rdkit.Chem import AllChem

# Path to your PDB file
pdb_file_path = 'k280_modi_frag12_30.pdb'

# Read the PDB file into an RDKit molecule object
# The removeHs=False argument can be useful for preserving explicit hydrogens
mol = Chem.MolFromPDBFile(pdb_file_path, removeHs=True)

if mol:
    # If the molecule was loaded successfully, convert it to a SMILES string
    smiles_string = Chem.MolToSmiles(mol, canonical=False, isomericSmiles=False, kekuleSmiles=True )
    print(f"SMILES: {smiles_string}")
else:
    print("Error: Could not load the PDB file.")


