function PT=PT(n)
%% Calculating all Pythagorean triples that can be the natural number n
format ShortG
if n<3
    disp(['The number ' num2str(n),' does not belong to any pythagorean triple!']);
else
    if mod(n,2)==0
        Results=[];
        for m=3:(n-1)
            Root=sqrt(n*n-m*m);
            if Root==fix(Root)
                if Root<m
                    Results=[Results;[Root,m,n]];
                else
                    Results=[Results;[m,Root,n]];
                end
            end
        end
        for m=(n+1):(n*n/4+1)
            Root=sqrt(m*m-n*n);
            if Root==fix(Root)
                if Root<n
                    Results=[Results;[Root,n,m]];
                else
                    Results=[Results;[n,Root,m]];
                end
            end
        end
    else
        Results=[];
        for m=3:(n-1)
            Root=sqrt(n*n-m*m);
            if Root==fix(Root)
                if Root<m
                    Results=[Results;[Root,m,n]];
                else
                    Results=[Results;[m,Root,n]];
                end
            end
        end
        for m=(n+1):((n*n+1)/2)
            Root=sqrt(m*m-n*n);
            if Root==fix(Root)
                if Root<n
                    Results=[Results;[Root,n,m]];
                else
                    Results=[Results;[n,Root,m]];
                end
            end
        end
    end
    PT=unique(Results,'rows'); % Delete duplicate rows
end