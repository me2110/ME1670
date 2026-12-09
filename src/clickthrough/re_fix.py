# Rod End review fixes (Marty's artifact comments)
# Dec 9: purple "Unchecked" pill on the Direction 2 checkbox step
s = next(s for s in S if s.get('html', '').startswith('Uncheck <strong>Direction 2</strong>'))
s['key'] = 'Unchecked'; s['kp'] = [212, 578]  # right of the label, clear of the cursor
