using System.Diagnostics.CodeAnalysis;

namespace SecA
{
    public class math
    {
        
        public static int sum(params int[] ary)
        {
            int total = 0;
            foreach (int i in ary)
            {
                total += i;
            }
            return total;
        }
      
    }
}