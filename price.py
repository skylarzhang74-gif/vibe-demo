import sys

def break_even(cost,shipping,commission_rate,return_rate,return_loss):
    if commission_rate + return_rate >= 1:
        raise ValueError ("佣金率+退货率>=100%，这个品做不了")
    fixed=cost+shipping + return_rate * return_loss
    return fixed / (1-commission_rate-return_rate)


if __name__=="__main__":
    cost=float(sys.argv[1])
    shipping=float(sys.argv[2])
    commission_rate=float(sys.argv[3])
    return_rate=float(sys.argv[4])
    return_loss=float(sys.argv[5])
    try:
        price=break_even(cost,shipping,commission_rate,return_rate,return_loss)
    except ValueError as e:
        print(f"算不了：{e}")
        sys.exit(1)
    print(f"保本价：{price:.2f}")