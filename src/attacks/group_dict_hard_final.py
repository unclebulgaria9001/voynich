"""The final group_dict.segment_words options chosen on PRACTICE seeds 90-99 (see group_dict_hard_practice.py).
noise: copying-error stage; split_compounds: drop groups that are two often-used groups joined (parts used at least
15 times each); cross_starts: the error stage at each penalty also restarts from every other penalty's cut."""
FINAL = {"noise": True, "split_compounds": 15, "cross_starts": True}
