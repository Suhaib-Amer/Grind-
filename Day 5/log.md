## Day 5 - [date]
**Built:** converted Book.price into a @property with a validated setter 
(reusing yesterday's price_validation). Confirmed inheritance passes it to 
Ebook correctly, and that invalid values raise ValueError.

**Confused by:** the mechanics of self._price — didn't click at first that 
_price is just a plain attribute name I chose, created the moment the 
setter runs, not something pre-declared.

**Review tomorrow:** property/setter mechanics — rebuild it from scratch 
on a fresh example without looking at today's code.