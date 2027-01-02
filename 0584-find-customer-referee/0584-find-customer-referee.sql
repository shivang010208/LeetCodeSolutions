select  a.name as name
from Customer a
join Customer b on a.id=b.id
where a.referee_id!=2 or a.referee_id is null;