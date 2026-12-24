clearvars
close
clc

A=imread('koshka.jpg');
A=rgb2gray(A); % Convert color image to B/W
[m,n]=size(A);
storageA=m*n;
A=double(A);
r = rank(A);

[U,S,V]=svd(A);
k=[5,25,50,75,100];
storage=k;
q=length(k);
total=m*n; %*ones(1,q);

for i=1:q
    X=U(:,1:k(i))*S(1:k(i),1:k(i))*(V(:,1:k(i)))';
    storage(i)=k(i)*(m+n+1);
    ratio(i) = 100*storage(i)/total; %(i);
    figure(i)
    imshow(uint8(X));
    str=sprintf('#Singular values: %d (de %d)',k(i),r);
    title(str);
    fprintf('#SV: %d (of %d). Intro to continue...\n',k(i),r);
    pause
end

fprintf('#Components (pixels in B/W) of the image: %d (%d x %d)\n', ...
    storageA, m, n)
fprintf('%5s%15s%12s\n','#SV','#Components','Ratio (%)');
fprintf('%5d%15d%12.2f\n',[k; storage; ratio]);

q=q+1;
figure(q)
imshow(uint8(A));
title('Original photography in B/W');

display('Intro to close all windows...');
pause
close(1:q);

fprintf('Important Notice: ')
fprintf('No animals were harmed in the making of this script.\n')


% Output
%#SV: 5 (of 337). Intro to continue...
%#SV: 25 (of 337). Intro to continue...
%#SV: 50 (of 337). Intro to continue...
%#SV: 75 (of 337). Intro to continue...
%#SV: 100 (of 337). Intro to continue...
%#Components (pixels in B/W) of the image: 250000 (500 x 500)
%  #SV    #Components   Ratio (%)
%    5           5005        2.00
%   25          25025       10.01
%   50          50050       20.02
%   75          75075       30.03
%  100         100100       40.04
%Intro to close all windows...