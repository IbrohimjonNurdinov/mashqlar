def cigar_party(cigars, is_weekend):
    if is_weekend:
        return cigars >= 40
    if cigars >= 40 and cigars <= 60:
        return True
    return False


print(cigar_party(30, False))
print(cigar_party(50, False))
print(cigar_party(70, True))
print(cigar_party(65, False))               