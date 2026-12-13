using System;
using System.Collections.Generic;

namespace Web2_Sec_A.Models;

public partial class TblLogin
{
    public int PkUid { get; set; }

    public string? StrUname { get; set; }

    public string? StrPassword { get; set; }
}
