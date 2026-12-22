function [M,W,Q,y,X]=inputs(root,panel,n,k)
% Read only the user-supplied panel and published spatial graph.
r=readtable(fullfile(root,'regions.csv'),'TextType','string');
id=r.id(r.group_size==n);
assert(numel(id)==n && issorted(id));
e=readmatrix(fullfile(root,'weights.csv'),'NumHeaderLines',1);
e=e(e(:,1)==n & e(:,2)==k,:);
[ok,i]=ismember(e(:,3),id);[ok2,j]=ismember(e(:,4),id);
assert(all(ok & ok2) && ~isempty(i));
W=full(sparse(i,j,e(:,5),n,n));
M=[id W];s=sum(W,2);s(s==0)=1;W=W./s;
A=readmatrix(panel,'NumHeaderLines',1);
assert(isequal(size(A),[812 4]));
A=sortrows(A(ismember(A(:,1),id),:),[2 1]);
assert(isequal(A(:,1),repmat(id,4,1)) && isequal(A(:,2),repelem([2010;2013;2017;2021],n)));
Q=reshape(A(:,3),n,4);
y=reshape(diff(Q,1,2)./[3 4 4],[],1);
X=A(1:3*n,3:4);
assert(all(isfinite([y X]),'all'));
end
