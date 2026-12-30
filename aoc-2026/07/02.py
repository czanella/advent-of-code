import re
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import lsqr

def parse_at(tokens):
    return {
        'variables': {
            tokens[0]: 1,
        },
        'right_side': np.array([int(x) for x in tokens[-1].split(',')])
    }

def parse_from(tokens):
    return {
        'variables': {
            tokens[0]: 1,
            tokens[-1]: -1,
        },
        'right_side': np.array([int(x) for x in tokens[2].split(',')]),
    }

def parse_between(tokens):
    return {
        'variables': {
            tokens[-3]: .5,
            tokens[-1]: .5,
            tokens[0]: -1,
        },
        'right_side': np.array([0, 0]),
    }

parsers = {
    'at': parse_at,
    'from': parse_from,
    'between': parse_between,
}

def parse_row(row):
    tokens = re.findall(r'\S+', row)
    for id, parser in parsers.items():
        if id in tokens:
            return parser(tokens)
    raise ValueError('Could not parse row', row)


# Parse all the expressions and organize them by variable
expressions_list = []
for row in open('./input.txt'):
    expressions_list.append(parse_row(row))


def solve_sparse_system(equations):
    # 1. Map every unique variable name to a column index
    var_to_idx = {}
    rows = []
    cols = []
    vals = []
    rhs_list = []

    for row_idx, eq in enumerate(equations):
        rhs_list.append(eq['right_side'])
        
        for var_name, coeff in eq['variables'].items():
            if var_name not in var_to_idx:
                var_to_idx[var_name] = len(var_to_idx)
            
            rows.append(row_idx)
            cols.append(var_to_idx[var_name])
            vals.append(coeff)

    num_eqs = len(equations)
    num_vars = len(var_to_idx)

    # 2. Construct the sparse matrix A
    A = csr_matrix((vals, (rows, cols)), shape=(num_eqs, num_vars), dtype=float)
    B = np.array(rhs_list, dtype=float)

    # 3. Solve the system (handles both 1D scalars and 2D+ vectors)
    if B.ndim == 1:
        # atol/btol set to 1e-12 for high numerical precision
        x_sol = lsqr(A, B, atol=1e-12, btol=1e-12)[0]
        return {var: float(x_sol[idx]) for var, idx in var_to_idx.items()}
    else:
        num_dims = B.shape[1]
        X_sol = np.zeros((num_vars, num_dims))
        for dim in range(num_dims):
            X_sol[:, dim] = lsqr(A, B[:, dim], atol=1e-12, btol=1e-12)[0]
        return {var: X_sol[idx].tolist() for var, idx in var_to_idx.items()}

print(solve_sparse_system(expressions_list)['X'])
