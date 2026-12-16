"""Controlled observation channel for 08.primary."""
import itertools

def filters(study,p,phase):
    """Controlled prefixes, conditional on the availability of each named channel."""
    def packet(label,likelihood,obs,persist=1.0):
        return dict(generated_model=f"{study}/{phase}/{label}",prior=[0.5,0.5],likelihood=likelihood,
            transition=[[persist,1-persist],[1-persist,persist]],observations=obs)
    def binary(x):return [[x,1-x],[1-x,x]]
    a=p["accuracy"]; c=p["compliance"]
    # Row order is (no audit,0), (no audit,1), (audit,0), (audit,1).
    law=[[sum((c if x else 1-c)*(a if x==u else 1-a)*
              (.5+(2*y-1)*p["strength"]*x*h) for x in (0,1))
            for h in (0,1)] for u,y in itertools.product((0,1),repeat=2)]
    return [packet("actual-compliance",law,[3,1])]
