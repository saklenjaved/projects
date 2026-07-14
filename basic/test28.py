# print total runs
# print overs bowled
# calcuate run rate ( runs / overs)
# did india create a good score ?? above 280 = strong, 250-280 = "competitive", "below 250" = weak


match = {
    "team": "india",
    "innings": {
        "total_score": 287,
        "wicket": 6,
        "overs": 50
    }
}

# print total runs

print(match['innings']['total_score'])

# print overs bowled

print(match['innings']['overs'])

# calcuate run rate ( runs / overs)

print(match['innings']['total_score'] / match['innings']['overs'] )

# did india create a good score ?? above 280 = strong, 250-280 = "competitive", "below 250" = weak

if match['innings']['total_score'] > 280:
    print("Strong")
elif match['innings']['total_score'] > 250:
    print("Competitive")
else:
    print("Weak")




