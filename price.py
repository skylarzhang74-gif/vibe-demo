import sys

def break_even(cost,shipping,commission_rate,return_rate):
    fixed=cost+shipping
    return fixed / (1-commission_rate-return_rate)


if __name__=="__main__":
    cost=float(sys.argv[1])
    shipping=float(sys.argv[2])
    commission_rate=float(sys.argv[3])
    return_rate=float(sys.argv[4])
    price = break_even(cost,shipping,commission_rate,return_rate)
    print(f"保本价：{price:.2f}")