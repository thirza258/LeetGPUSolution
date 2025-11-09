import torch

def solve(A: torch.Tensor, B: torch.Tensor, C: torch.Tensor, N: int):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    A = A.to(device)
    B = B.to(device)
    C = C.to(device)

    if not A.is_cuda:
        A = A.cuda()
    if not B.is_cuda:
        B = B.cuda()
    if not C.is_cuda:
        C = C.cuda()
        
    A = A.float()
    B = B.float()
    C = C.float()
    C[:N] = A[:N] + B[:N]

def test_solve():
    A = torch.randn(1000, 3)
    B = torch.randn(1000, 3)
    C = torch.randn(1000, 3)
    N = 1000
    solve(A, B, C, N)
    assert torch.allclose(C, A + B)

if __name__ == "__main__":
    test_solve()