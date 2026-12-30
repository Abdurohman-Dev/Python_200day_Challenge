lab_results = {
    "Batch_A": {"BSL-01": 48.5, "RHY-02": 72.4, "SCR-03": 50.1},
    "Batch_B": {"AND-04": 58.9, "HLT-05": 0.5, "GRN-06": 71.0}
}
flattening = {
    f"[{batch}] {code}": silica 
    for batch, code in lab_results.items() 
    for code, silica in code.items() 
    if silica > 60
}
print(flattening)
# clear_results = {
#     batch: {
#         code: "Felsic" if silica > 55 else "Mafic" 
#         for code, silica in samples.items()
#     }
#     for batch, samples in lab_results.items()
#     }
# print(clear_results)